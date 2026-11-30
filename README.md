# reversetok48 — TikTok 48.0.2 request signer

Offline signer for `com.zhiliaoapp.musically` **48.0.2** (version code `480002`,
MetaSec SDK `v05.03.04-ov-android`). Verified byte-exact against captured
traffic (`ground_truth.txt`, `ground_truth_argus.json`).

## Layout

```
tiktok_48.0.2/
├── pyproject.toml
├── ground_truth.txt            # captured request (Gorgon/Ladon reference)
├── ground_truth_argus.json     # captured X-Argus protobuf reference
├── reversetok48/
│   ├── __init__.py             # public API
│   ├── __main__.py             # python -m reversetok48
│   ├── signer.py               # orchestrator: build headers + optional HTTP
│   ├── argus.py                # X-Argus: protobuf, SM3, Simon, AES envelope
│   ├── gorgon.py               # X-Gorgon (8404801f prefix, 48.0.2 keystream)
│   └── ladon.py                # X-Ladon (34-round block cipher)
└── tests/
    └── verify_signers.py       # ground-truth checks (run this)
```

## Verify

```sh
cd tiktok_48.0.2
python tests/verify_signers.py
```

Expected: `ALL CHECKS PASSED` (Gorgon, Argus protobuf, Ladon all match capture).

## Use

```sh
python -m reversetok48 --sign-only          # print headers only
python -m reversetok48 <url> --body '<json>' # sign + send (needs requests)
```

```py
from reversetok48 import sign
headers, request_headers = sign(url, body, cookie, method)
```

## Notes

- `signer.PERSONA` carries per-install values (deviceId, installId, dynSeed,
  deviceToken, f34-f36) from the capture; swap for your own device.
- Gorgon prefix/keystream and Argus keys are build-specific. For 48.2.x re-resolve
  from `libmetasec_ov.so` of that build; do not reuse 48.0.2 constants blindly.