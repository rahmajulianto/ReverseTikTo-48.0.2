"""Deterministic ground-truth checks for reversetok48 (TikTok 48.0.2)."""

from base64 import b64decode
from hashlib import md5
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from reversetok48.argus import build_protobuf, decrypt_argus, resolve_persona
from reversetok48.gorgon import gorgon
from reversetok48.ladon import ladon
from reversetok48.signer import SAMPLE_BODY, SAMPLE_URL

ROOT = Path(__file__).resolve().parents[1]
KHRONOS = 1795927076
GORGON = "8404801f00007c18b11909d95286a46365278d15626573fd9849"

text = (ROOT / "ground_truth.txt").read_text(encoding="utf-8")
ladon_token = text.split("x-ladon: ", 1)[1].splitlines()[0]

actual = gorgon(urlsplit(SAMPLE_URL).query, KHRONOS, md5(SAMPLE_BODY).digest())
assert actual == GORGON, f"X-Gorgon mismatch: {actual}"
print(f"ground-truth X-Gorgon: MATCH ({actual})")

gt = json.loads((ROOT / "ground_truth_argus.json").read_text(encoding="utf-8"))
captured = decrypt_argus(gt["token"])
persona = resolve_persona({
    "deviceId": "7713412407414343188",
    "installId": "7713413327398340373",
    "appId": "1233",
    "licenseId": 2142840551,
    "appVersion": "48.0.2",
    "sdkVersion": "v05.03.04-ov-android",
    "model": "Redmi Note 7",
    "channel": "googleplay",
})
built = build_protobuf(
    persona,
    urlsplit(gt["url"]).query,
    md5(gt["body"].encode()).digest(),
    gt["khronos"],
    gt["nonce"],
    profile=gt["profile"],
    f15_counter=gt["f15_counter"],
    f31=gt["f31"],
    f32=bytes.fromhex(gt["f32"]),
)
assert built == captured, "X-Argus protobuf mismatch"
print(f"ground-truth X-Argus ({gt['profile']}): protobuf MATCH ({len(built)} bytes)")

random4 = b64decode(ladon_token)[:4]
assert ladon(KHRONOS, 2142840551, 1233, random4) == ladon_token
print("ground-truth X-Ladon: MATCH")
print("ALL CHECKS PASSED")