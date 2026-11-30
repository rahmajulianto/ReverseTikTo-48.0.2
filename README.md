# TikTok 48.0.2 Request Signer

Offline signer untuk `com.zhiliaoapp.musically` **48.0.2** (version code `480002`,
MetaSec SDK `v05.03.04-ov-android`). Semua header (`X-Argus`, `X-Gorgon`,
`X-Ladon`, `X-Khronos`, `X-Ss-Req-Ticket`, `X-Ss-Stub`, `X-Tt-Dp`) dihasilkan
lokal tanpa device, sudah cocok byte-per-byte dengan capture asli.

## Struktur

```
tiktok_48.0.2/
├── pyproject.toml
├── README.md
├── src/
│   ├── __init__.py     # API publik: sign(), PERSONA, SAMPLE_*
│   ├── __main__.py     # python -m src
│   ├── client.py       # orkestrator: bangun header + kirim HTTP (opsional)
│   ├── x_argus.py      # X-Argus: protobuf, SM3, Simon-128/256, AES-128-CBC
│   ├── x_gorgon.py     # X-Gorgon: prefix 8404801f + keystream 48.0.2
│   └── x_ladon.py      # X-Ladon: cipher blok 34 ronde
└── traffic/            # contoh request+response asli (status 200) dari app
    ├── README.md       # tabel endpoint: mall, shop, cart, voucher, bill, feed
    └── *.json          # entry HAR lengkap per endpoint
```

Contoh traffic (semua `code:0` / status 200 dari server asli): `traffic/README.md`.

## Syarat

- Python 3.10+
- `requests` hanya untuk mode kirim HTTP (opsional, `pip install requests`)

## Cara pakai

### 1. Sign saja (tanpa kirim)

```sh
cd tiktok_48.0.2
python -m src --sign-only
```

Output:

```
X-Gorgon: 8404801f00007c18b11909d95286a46...
X-Khronos: 1796037757
X-Ladon: okUjpVsx7Uc/d1kbU5UzUI6oRPlN0hVTC...
X-Argus: aMO2HaG/FV5aX4PKscm0IgQ/U0IZOO...
X-Ss-Stub: 5AEB49CA793A2797A969548F9E20E7DC
```

### 2. Sign + kirim request

```sh
python -m src "https://oec22-normal-alisg.tokopediax.com/api/v2/mall/shop_tab/reach/get?..." \
  --body '{"mall_version":"v3","reach_scene":2}' \
  --cookie "odin_tt=...; store-idc=alisg; install_id=..."
```

Output:

```
HTTP 200 len 40
{"code":0,"data":{},"message":"success"}
```

### 3. Dari Python

```py
from src import sign

headers, request_headers = sign(
    url="https://api16-normal-useast5.tiktokv.us/aweme/v1/feed/?aid=1233&version_name=48.0.2",
    body=b'{"key":"value"}',
    cookie="odin_tt=...; store-idc=alisg",
    method="POST",
)
# headers       -> dict header X-* untuk dipasang manual
# request_headers -> dict siap pakai untuk requests/httpx
```

## PERSONA

`src/client.py` → `PERSONA` berisi identitas device dari capture:

| Field | Nilai | Sumber |
|---|---|---|
| `deviceId` | `7713412407414343188` | capture |
| `installId` | `7713413327398340373` | capture |
| `appId` | `1233` | fixed TikTok |
| `licenseId` | `2142840551` | capture |
| `appVersion` | `48.0.2` | build |
| `sdkVersion` | `v05.03.04-ov-android` | protobuf field 8 |
| `model` | `Redmi Note 7` | capture |
| `channel` | `googleplay` | capture |

Ganti `deviceId`/`installId` dengan device lu sendiri. `dynSeed`, `deviceToken`,
`f34`–`f36` di `x_argus.py`→`resolve_persona` adalah nilai per-install dari capture;
untuk device baru, nilai ini harus diambil dari traffic device tersebut.

## Build-specific constants

Semua konstanta build ada di:

- `x_gorgon.py` → `PREFIX` (`8404801f0000`), `KEYSTREAM` (20 byte)
- `x_argus.py` → `ARGUS_SIGN_KEY`, `ARGUS_AES_KEY`, `ARGUS_AES_IV`, `DEFAULT_HEADER`, `DEFAULT_TRAILER`

Untuk naik ke **48.2.x**: ganti `appVersion`/`versionCode`/`sdkVersion` di `PERSONA`,
lalu resolve ulang `PREFIX`+`KEYSTREAM` Gorgon dan kunci Argus dari `libmetasec_ov.so`
build 48.2. Jangan pakai konstanta 48.0.2 mentah-mentah.

## Catatan

- `X-Argus` protobuf: field 1–36, profil `shop_tab`/`caravel` sudah decode.
- `f26` tail (dynamic task output) dan `dynSeed` tidak bisa diturunkan offline —
  dibawa sebagai parameter/persona default dari capture.
- Gorgon 48.0.2: prefix `8404801f`, keystream `D7E1E7E7...`, 20-byte permutation.
- Ladon: 34 ronde, key dari `MD5(random4 || aid)`, payload `"{khronos}-{licenseId}-{aid}"`.