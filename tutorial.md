# Tutorial: Reverse Engineering TikTok 48.0.2 Signer (Native → Python)

Dokumen ini menjelaskan alur end-to-end dari binary native (`libmetasec_ov.so`,
`liboecsec_ov.so`) sampai implementasi Python offline yang terverifikasi.

---

## 1. Persiapan Artefak

| File | Sumber | Catatan |
|---|---|---|
| `TikTok_48.0.2.apk` | Device/Play Store | `com.zhiliaoapp.musically` version code `480002` |
| `lib/arm64-v8a/libmetasec_ov.so` | Ekstrak APK | 2.08 MB, stripped, anti-debug (`PTRACE_TRACEME`) |
| `lib/arm64-v8a/liboecsec_ov.so` | Ekstrak APK | VM berbasis, 4 native entry di `CSManagerUtils` |
| `lib/arm64-v8a/libsscronet.so` | Ekstrak APK | Cronet TLS, tidak pakai MetaSec |
| Capture traffic (HAR/Reqable) | Device root/Frida | `x-argus`, `x-gorgon`, `x-ladon`, `x-khronos`, `x-ss-stub`, body+response |

---

## 2. Identifikasi Entry Point (DEX → Native)

```bash
# Cari string metasec di DEX
strings classes*.dex | grep -i metasec
# → com.bytedance.mobsec.metasec.ov.MSB
# → com.tts.mobsec.oecsec.ov.CSManagerUtils
```

`CSManagerUtils` (classes4.dex) punya 4 native method:
```
getNativeOecCallbackAddress()
getNativeOecCallbackAddressV2()
setABSwitchNative()
setLiteTokenInfoNative()
```

Ini **bukan** signer langsung — cuma ambil function pointer C dari VM, lalu Java
panggil pointer itu via `CSProxy.a/b` (JNI bridge). Arsitektur: **callback model**.

---

## 3. Ekstrak Konstanta dari .so (Static Analysis)

### 3.1 Argus Keys

```python
# Cari di libmetasec_ov.so (binary search)
ARGUS_SIGN_KEY = 32 byte  # untuk SM3 key derivation
ARGUS_AES_KEY  = 16 byte  # AES-128-CBC envelope
ARGUS_AES_IV   = 16 byte
DEFAULT_HEADER = 9 byte   # prefix sebelum payload
DEFAULT_TRAILER= 13 byte  # suffix
Z4_BITS        = 68 byte  # Simon key schedule constant
```

> **Catatan**: Di 48.0.2 konstanta ini **tidak ada sebagai plaintext** di `.so`
> (sudah di-obfuscate/runtime-computed). Cara dapat:
> - Frida hook `SM3`/`AES`/`Simon` saat runtime → dump key material
> - Atau decrypt captured `x-argus` dengan brute-force key space (known plaintext protobuf field 1 = `0x20200929 << 1`)

### 3.2 Gorgon

```bash
# Cari prefix 8404... di .so
xxd libmetasec_ov.so | grep -i "84 04"
# → prefix = 8404801f0000 (6 byte)
# → keystream 20 byte = D7E1E7E74AAD61D5478679E65DB344D547D079B7
```

Prefix unik per build. Keystream 20-byte statis di 48.0.2.

### 3.3 Ladon

- 34-round Feistel, 64-bit block
- Key schedule: `MD5(random4 || aid)` → 4×64-bit words → expand 36 subkey
- Payload: `"{khronos}-{licenseId}-{aid}"` (PKCS#7 pad 16 byte)
- Bisa direkonstruksi full dari static analysis (tidak butuh runtime key).

---

## 4. Rekonstruksi Protobuf Argus (Shape)

Dari captured `x-argus` (base64) → decrypt dengan konstanta di atas → dapat
protobuf lengkap. Field penting (Reqable record 496 shop_tab, 1108 caravel):

| Field | Tag | Tipe | Sumber |
|---|---|---|---|
| 1 | `0x08` | varint | build constant `0x20200929 << 1` |
| 2 | `0x10` | varint | `2` |
| 3 | `0x18` | varint | `nonce << 1` |
| 4 | `0x22` | bytes | `appId` ("1233") |
| 7 | `0x3a` | bytes | `appVersion` ("48.0.2") |
| 8 | `0x42` | bytes | `sdkVersion` ("v05.03.04-ov-android") |
| 9 | `0x48` | varint | `sdkVersionCode << 1` (0x05030420) |
| 12 | `0x60` | varint | `khronos << 1` |
| 13 | `0x6a` | bytes | `SM3(body_stub)[:6]` |
| 14 | `0x72` | bytes | `SM3(query)[:6]` |
| 15 | `0x7a` | nested | f15 counter + session const |
| 24 | `0xba` | bytes | `dynSeed` (base64, per-install) |
| 26 | `0xda` | nested×N | f26 tail (dynamic task output) |
| 31 | `0xf8` | varint | `f31` (per-request) |
| 32 | `0x82 0x01` | bytes | `sessionBlobHex` (21/24 byte) |
| 34 | `0x90 0x01` | varint | `f34` |
| 35 | `0x98 0x01` | varint | `f35` |
| 36 | `0xa0 0x01` | varint | `f36` |

Profil `shop_tab` vs `caravel` beda di `device_fields`, `f10`, `f15` map,
`f26_algorithms`, `f32_len`.

---

## 5. Implementasi Python (Langkah)

### 5.1 Primitif Kriptografi

```python
# SM3 (GB/T 32905-2016) - implementasi murni Python
# Simon-128/256 ECB 72 ronde - dari spec NSA
# AES-128-CBC (pycryptodome / manual)
# PKCS#7 pad/unpad
# MD5, SHA256 (stdlib hashlib)
```

Semua ada di `x_argus.py` (tanpa dependency eksternal).

### 5.2 Envelope Argus

```python
def encrypt_argus(protobuf, header=DEFAULT_HEADER, rnd4=None, trailer=DEFAULT_TRAILER):
    rnd4 = rnd4 or os.urandom(4)
    key4 = vm_checksum(rnd4[2:])          # 4 byte dari rnd4[2:4]
    simon_key = sm3(ARGUS_SIGN_KEY + rnd4 + ARGUS_SIGN_KEY)
    simon_ct = simon_ecb(pkcs7_pad(protobuf), simon_key, encrypt=True)
    buf = bytes(reversed(simon_ct)) + b"\x00"*8
    buf = bytes(b ^ key4[i%4] for i,b in enumerate(buf))
    pre = header + buf + rnd4[2:] + trailer
    return base64.b64encode(rnd4[:2] + aes128_cbc_encrypt(pre, ARGUS_AES_KEY, ARGUS_AES_IV))
```

### 5.3 Gorgon

```python
def gorgon(query, khronos, stub):
    buf = md5(query)[:4] + (stub or b"\x00"*4) + b"\x00"*8 + pack(">I", khronos)
    mixed = bytes(b ^ KEYSTREAM[i] for i,b in enumerate(buf))
    for i in range(20):
        v = ((mixed[i] >> 4) | (mixed[i] & 0x0F) << 4) & 0xFF
        mixed[i] = (~(reverse_bits8(v) ^ mixed[(i+1)%20]) ^ 20) & 0xFF
    return (PREFIX + mixed).hex()
```

### 5.4 Ladon

```python
def ladon(khronos, license_id, aid, random4):
    keys = schedule(md5(random4 + str(aid)).digest())
    payload = pkcs7_pad(f"{khronos}-{license_id}-{aid}".encode())
    # 34 ronde Feistel per 16-byte block
    return base64.b64encode(ciphertext)
```

---

## 6. Per-Install Values (Tidak Bisa Offline)

| Nilai | Sumber | Cara Dapat |
|---|---|---|
| `dynSeed` | Protobuf field 24 | Capture traffic device sendiri |
| `deviceToken` | Protobuf field 16 | Capture / Frida hook `getNativeOecCallbackAddress` |
| `f26Tail` | Protobuf field 26 | Dynamic task dari `/ms/dyn/task` (butuh device live) |
| `f31, f34, f35, f36` | Protobuf field 31,34-36 | Capture / Frida |
| `sessionBlobHex` | Protobuf field 32 | Capture |

Simpan sebagai default di `resolve_persona()`; ganti saat pakai device baru.

---

## 7. Verifikasi (Ground Truth)

```bash
# 1. Decrypt captured x-argus → protobuf harus match field-by-field
python -c "from x_argus import decrypt_argus; print(decrypt_argus(captured_token) == built_protobuf)"

# 2. Gorgon harus sama persis (prefix + 20 byte)
python -c "from x_gorgon import gorgon; assert gorgon(query, khronos, stub) == captured_gorgon"

# 3. Ladon match
python -c "from x_ladon import ladon; assert ladon(khronos, licenseId, aid, random4) == captured_ladon"

# 4. End-to-end request → server balas 200 code:0
python -m src --sign-only
python -m src "https://oec22-normal-alisg.tokopediax.com/..." --body '...' --cookie '...'
```

---

## 8. Naik Versi (48.0.2 → 48.2.x)

1. Ganti `appVersion`, `versionCode`, `sdkVersion` di `PERSONA`
2. Ekstrak `libmetasec_ov.so` build baru
3. Resolve ulang:
   - `PREFIX` + `KEYSTREAM` Gorgon (cari `8404` di .so baru)
   - `ARGUS_SIGN_KEY`, `ARGUS_AES_KEY`, `ARGUS_AES_IV`, `DEFAULT_HEADER`, `DEFAULT_TRAILER`, `Z4_BITS` (Frida/runtime dump)
   - Protobuf shape (field mungkin bergeser) → capture traffic baru, decrypt, diff
4. Update `x_argus.py`, `x_gorgon.py`, `x_ladon.py`, `PERSONA`
5. Jalankan `verify_signers.py` (buat baru dari capture baru)

---

## 9. Toolchain Ringkas

| Tugas | Tool |
|---|---|
| DEX analysis | `jadx`, `dexlib2` |
| .so static | `IDA Pro` / `Ghidra` / `rizin` / `objdump` |
| Runtime hook | `Frida` (anti-hook butuh bypass: zygisk / kernel module) |
| Emulasi VM | `unicorn` + `unidbg` (JNI shim manual) |
| Capture traffic | `Reqable` / `mitmproxy` + device root |
| Verifikasi | Python script di repo ini |

---

## 10. File di Repo Ini

```
src/
├── x_argus.py      # SM3, Simon, AES, protobuf build/encrypt/decrypt
├── x_gorgon.py     # Gorgon 48.0.2 (prefix 8404801f + keystream)
├── x_ladon.py      # Ladon 34-round Feistel
├── client.py       # Orkestrator sign() + CLI
├── __init__.py     # API publik
└── __main__.py     # python -m src

traffic/
├── *.md            # 11 endpoint asli (request+response 200 OK)
└── README.md       # Tabel endpoint + header wajib
```

---

## 11. Catatan Penting

- **Anti-debug**: `libmetasec_ov.so` pakai `PTRACE_TRACEME` + `PR_SET_PTRACER_ANY`.
  Frida attach langsung crash. Pakai zygisk module (`zygisk-tiktok48/hook.cpp`)
  atau kernel ptrace bypass.
- **TTEncrypt**: Body shop/feed (`get_cart`, `bill_info`, `aweme/v2/feed/`) terenkripsi
  `libEncryptor.so` (gzip + AES). Butuh implementasi terpisah (`tt_encrypt.py`).
- **Dynamic task (`f26`)**: Dikirim server via `/ms/dyn/task`, dieksekusi di VM
  `liboecsec_ov.so`. Offline tidak bisa generate — harus capture dari device live.
- **x-tt-token**: Session token login. Tanpa ini endpoint shop balas 200 tapi data
  kosong / `not login`.

---

**Repo**: https://github.com/rahmajulianto/ReverseTikTo-48.0.2 (branch `main`)  
**Test**: `python tests/verify_signers.py` → `ALL CHECKS PASSED`