# POST `https://oec22-normal-alisg.tokopediax.com/api/v2/mall/shop_tab/reach/get`

**Status**: `200`

## Request

```
https://oec22-normal-alisg.tokopediax.com/api/v2/mall/shop_tab/reach/get?device_platform=android&os=android&ssmix=a&_rticket=1796008676678&channel=googleplay&aid=1233&app_name=musical_ly&version_code=480002&version_name=48.0.2&manifest_version_code=2024800020&update_version_code=2024800020&ab_version=48.0.2&resolution=1080*2122&dpi=460&device_type=Redmi%20Note%207&device_brand=Xiaomi&language=en&os_api=29&os_version=10&ac=wifi&is_pad=0&current_region=ID&app_type=normal&sys_region=US&last_install_time=1794439807&timezone_name=GMT&residence=ID&app_language=en&timezone_offset=0&host_abi=arm64-v8a&locale=en&ac2=wifi5g&uoo=0&op_region=ID&build_number=48.0.2&region=US&ts=1796008676&iid=7713795597757204242&device_id=7707058164441630216
```

Header penting:

```
x-bd-kmsv: 0
x-ss-req-ticket: 1796008676688
x-tt-pba-encode: 4020
x-tt-referer: https://lf16-gecko-source.tiktokcdn.com/obj/byte-gurd-source-sg/tiktok/fe/live/tiktok_ecom_hybrid_mall/global_runtime/runtime/template.sea.js
x-tt-token: 036bd6d9c85a6d6bb5bb36457cfba1e692010c9fa91aca2fb6abf27257c423650621a846a74aac2f756f7aafc7b65126ada0acc2088fa24266056cce150f2755fbc896015e5c7f382f76b08647b8006bcc6d64b6d9a9a27758027685bfeec5deb056d--0a4e0a202955f1835343b524c34d32160142c725fe9e0689d7a5cca0dccfd2ea735a78d71220a4b37e9064366e60581f781dcdbf9f19e2efa079e0c38f2f7232e8b64853f1eb1801220674696b746f6b-3.0.1
x-vc-bdturing-sdk-version: 2.4.4.i18n
x-tt-request-tag: n=0;nr=111;bg=0;s=-1;p=0
content-type: application/json
x-ss-stub: 5AEB49CA793A2797A969548F9E20E7DC
x-tt-store-region: id
x-tt-store-region-src: uid
x-ss-dp: 1233
x-tt-trace-id: 00-2a758f23106af4f8911ad146084204d1-2a758f23106af4f8-01
user-agent: com.zhiliaoapp.musically/2024800020 (Linux; U; Android 10; en; Redmi Note 7; Build/QKQ1.190910.002; Cronet/TTNetVersion:61c46069 2026-11-11 QuicVersion:11b0c8c6 2026-10-27)
x-argus: IT+mTbOhbzLeSf0sDbAbddneFuEyjiK2wNbCbOB26cT/5cS+vFgu/f0JVfKijTYfr7N7yxtZCdv5xFTMQ8TxI61wFrgJe3CuKY1D9fvjJUF9c7n1Co6JGnMXUXAwJ8AyVwumYqlQEqVm5n683Hb8jt2lKyaFqTQTaqTGw9pkEGZmrzgVI+0MDbDzZoqYmXm0wIy6+ZCxIMApzdzMMn++ZfxyEmuDScvWJsK+o7okk+E3diJ0fzGmMF2Yj2pMC/DNZC9TvvwBGCETQlGF3BbplPIzA/8sUFhPIpkD15GHqfanGIRUd7+jO/+MUihIRpnL9jxULcA4mf7UjJDhkIjxqVil241qqc2FdrWUJfmLq2nZXemdcaO/etGYRChtWEkQUO57bslcfSyYpuoJ8CFSwPrYGuUzgrTkQdNXcQ00QyKMga6DBtVmIXR1SaV6yPKixbn6TqZicgezyc/XmveCRav9YAHlrF4EvFDeNrSAB5+4YApY9iOIggA49QExsWrd4Vi9zEaNARFWxYNSPDloHFuGrmDuxCYjRRfKjKv6Iyva57SHGvdUNnr+qCLCZ65pQfyI4PtnGUSFfg+nPUql4WQHCH5OyDywX2BVsDqNs7q9Vj0sDdRTJXUvyEbDF8iUhv15MJlfrbfMerNhgBgrMQk1MUiFebFzfdTQ6FQ6su4Pmbd7hAxQHF5yIkPXNEZS6HRt5YbUs1NC/2LjzWA4B43T7gZp0u8crupmgxuKRs3DjoqABx+zi6c5tPFbPgQZgUzAqNokMnf2Uu7uqaZEFGlq
x-gorgon: 840440661000b865d937de3b8f2ea4b36e7dea7e327f2428c0d6
x-khronos: 1796008676
x-ladon: ZmU5Kgc0I+r26GTqHphCZnX+QH9F3F2SO2zekWOjsyvJZDD2
x-tts-csid: yNkBAwIACbkACQY20KMAAAC4AAABVyVCF0Ki7NNqz8yQ3b/Rtr7vOdMyL0qS2R0G0mydHTeaiWPvEIFchd6rgeAOgSfG+hx/DpJ67BKkMjTnGoAdksfiTZoFsPNW+txCGjHQJDmEearFVzZIrvf9RfZeGiz8RnmtxDOqKMZpc69UBu7XfGqAk1R3REY0xJ2/fp0X7ZlidRzQ00O2qsHO0PUjXOt1yzOQcrV6t8/u9K1v8xqqwU087Xidm48XQy7+FuzS5uN+J3ylL647k6Jy0UzOWGT9EB+6LEcwjJZ+wE2ckrdnvGGxJZrIYIzDA/uW7JhDIlOW9C8XwTDDzjdTVol5G+I6JubeXmo3qMUzuJhRuiQGatk2FS/ooLm2NQrRQ9JfaUkTHBwG3FH0IYsTNE7AFDUSky34p0SG78N8ndA6lyNpw1WFd605wGdIIiXKV9s9rBsffSmAwUtpyMwr9wQ5FkLexFAG8OCoYa64L4Fs
```

Body:

```
{"mall_version":"v3","reach_scene":2}
```

## Response

```
{"code":0,"data":{},"message":"success"}
```
