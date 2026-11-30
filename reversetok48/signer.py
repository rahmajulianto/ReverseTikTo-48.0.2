"""Offline TikTok 48.0.2 request signer implemented by this project."""

import argparse
from hashlib import md5
import os
import sys
import time
from urllib.parse import urlsplit

from reversetok48.argus import build_protobuf, encrypt_argus, resolve_persona
from reversetok48.gorgon import gorgon
from reversetok48.ladon import ladon

PERSONA = {
    "deviceId": "7713412407414343188",
    "installId": "7713413327398340373",
    "appId": "1233",
    "licenseId": 2142840551,
    "appVersion": "48.0.2",
    "versionCode": "2024800020",
    "model": "Redmi Note 7",
    "device": "lavender",
    "release": "10",
    "resolution": "1080x2122",
    "dpi": 460,
    "channel": "googleplay",
    "sdkVersion": "v05.03.04-ov-android",
}
UA = "com.zhiliaoapp.musically/2024800020 (Linux; U; Android 10; en; Redmi Note 7; Build/QKQ1.190910.002; Cronet/TTNetVersion:61c46069 2026-11-11 QuicVersion:11b0c8c6 2026-10-27)"

SAMPLE_URL = "https://oec22-normal-alisg.tokopediax.com/api/v2/mall/shop_tab/reach/get?device_platform=android&os=android&ssmix=a&_rticket=1795927075236&channel=googleplay&aid=1233&app_name=musical_ly&version_code=480002&version_name=48.0.2&manifest_version_code=2024800020&update_version_code=2024800020&ab_version=48.0.2&resolution=1080*2122&dpi=460&device_type=Redmi%20Note%207&device_brand=Xiaomi&language=en&os_api=29&os_version=10&ac=wifi&is_pad=0&current_region=ID&app_type=normal&sys_region=US&last_install_time=1795920920&timezone_name=GMT&residence=ID&app_language=en&timezone_offset=0&host_abi=arm64-v8a&locale=en&ac2=wifi&uoo=0&op_region=ID&build_number=48.0.2&region=US&ts=1795927074&iid=7713413327398340373&device_id=7713412407414343188"
SAMPLE_BODY = b'{"mall_version":"v3","reach_scene":2}'
SAMPLE_COOKIE = "odin_tt=dab5d01ea6c1c962d0947c82574dcb2d2c3a4f953805b82486265e1eb7493f9e758b614632a63d7e6ad7a016ecb2a7abc8ec3fa6a8ebf5b118635d74d52e2ec962e1e731fe00ac8c7ad87dfb8d1f3212; store-idc=alisg; store-country-code=id; store-country-code-src=did; store-country-sign=MEIEDB1bijYijhHXTXTmUQQgCfV0WH6QKJEl8AoPMoS4vCjlRg-rhRQLaW75BdhT6Z8EEPAeLgFJDnDCfcetjfL3sQI; install_id=7713413327398340373; ttreq=1$0fa686e4b47238bb2dcb84fed82d4458977f845e"


def sign(url: str, body: bytes = b"", cookie: str = SAMPLE_COOKIE, method: str = "POST"):
    parsed = urlsplit(url)
    if not parsed.scheme or not parsed.netloc:
        raise ValueError(f"invalid URL: {url}")

    now_ns = time.time_ns()
    khronos = now_ns // 1_000_000_000
    stub = md5(body).digest()
    persona = resolve_persona(PERSONA)
    nonce = int.from_bytes(os.urandom(4), "big") & 0x7FFFFFFF
    protobuf = build_protobuf(persona, parsed.query, stub, khronos, nonce)

    headers = {
        "X-Argus": encrypt_argus(protobuf),
        "X-Gorgon": gorgon(parsed.query, khronos, stub),
        "X-Khronos": str(khronos),
        "X-Ss-Req-Ticket": str(now_ns // 1_000_000),
        "X-Ladon": ladon(khronos, persona["licenseId"], int(persona["appId"]), os.urandom(4)),
        "X-Ss-Stub": stub.hex().upper(),
        "X-Tt-Dp": persona["appId"],
    }
    request_headers = {
        "host": parsed.netloc,
        "content-length": str(len(body)),
        "cookie": cookie,
        "content-type": "application/json",
        "user-agent": UA,
        **{name.lower(): value for name, value in headers.items()},
    }
    return headers, request_headers


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", nargs="?", default=SAMPLE_URL)
    parser.add_argument("--body", default=SAMPLE_BODY.decode())
    parser.add_argument("--cookie", default=SAMPLE_COOKIE)
    parser.add_argument("--method", default="POST")
    parser.add_argument("--sign-only", action="store_true")
    args = parser.parse_args()

    body = args.body.encode()
    headers, request_headers = sign(args.url, body, args.cookie, args.method)
    for name in ("X-Gorgon", "X-Khronos", "X-Ladon", "X-Argus", "X-Ss-Stub"):
        print(f"{name}: {headers[name]}")
    if args.sign_only:
        return 0

    import requests
    import urllib3

    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    response = requests.request(
        args.method,
        args.url,
        headers=request_headers,
        data=body,
        verify=False,
        timeout=15,
    )
    print("HTTP", response.status_code, "len", len(response.content))
    print(response.text[:300])
    return 0


if __name__ == "__main__":
    sys.exit(main())