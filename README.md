# TikTok 48.0.2 Request Signer

Offline signer `com.zhiliaoapp.musically` **48.0.2** (version code `480002`,
MetaSec SDK `v05.03.04-ov-android`). Header `X-Argus`, `X-Gorgon`, `X-Ladon`,
`X-Khronos`, `X-Ss-Req-Ticket`, `X-Ss-Stub`, `X-Tt-Dp` dihasilkan lokal,
cocok byte-per-byte dengan capture asli.

## Struktur

```
tiktok_48.0.2/
├── pyproject.toml
├── README.md
├── src/
│   ├── __init__.py     # API: sign(), PERSONA, SAMPLE_*
│   ├── __main__.py     # python -m src
│   ├── client.py       # orkestrator + CLI
│   ├── x_argus.py      # X-Argus (protobuf, SM3, Simon, AES)
│   ├── x_gorgon.py     # X-Gorgon (prefix 8404801f + keystream)
│   └── x_ladon.py      # X-Ladon (34 ronde)
└── traffic/            # contoh request+response asli (200 OK)
    └── *.md            # per endpoint: mall, shop, cart, voucher, bill, feed
```

## Syarat

- Python 3.10+
- `requests` (opsional, buat mode kirim HTTP)

## Pakai

```sh
cd tiktok_48.0.2

# 1. sign saja
python -m src --sign-only

# 2. sign + kirim
python -m src "https://oec22-normal-alisg.tokopediax.com/api/v2/mall/shop_tab/reach/get?..." \
  --body '{"mall_version":"v3","reach_scene":2}' --cookie "odin_tt=...; store-idc=alisg"
```

```py
from src import sign
headers, request_headers = sign(url, body, cookie, method)
```

## PERSONA (`src/client.py`)

| Field | Nilai |
|---|---|
| `deviceId` | `7713412407414343188` |
| `installId` | `7713413327398340373` |
| `appId` | `1233` |
| `licenseId` | `2142840551` |
| `appVersion` | `48.0.2` |
| `sdkVersion` | `v05.03.04-ov-android` |
| `model` | `Redmi Note 7` |
| `channel` | `googleplay` |

Ganti `deviceId`/`installId` punya lu. `dynSeed`, `deviceToken`, `f34`–`f36` di
`x_argus.py`→`resolve_persona` nilai per-install dari capture.

## Konstanta build

- `x_gorgon.py` → `PREFIX` `8404801f0000`, `KEYSTREAM` 20 byte
- `x_argus.py` → `ARGUS_SIGN_KEY`, `ARGUS_AES_KEY`, `ARGUS_AES_IV`, `DEFAULT_HEADER`, `DEFAULT_TRAILER`

Naik ke 48.2.x: ganti `appVersion`/`versionCode`/`sdkVersion` di `PERSONA`, resolve
ulang `PREFIX`+`KEYSTREAM` Gorgon + kunci Argus dari `libmetasec_ov.so` 48.2.

## Traffic

Contoh 200 OK: `traffic/README.md` (mall, shop, cart, voucher, bill, feed).