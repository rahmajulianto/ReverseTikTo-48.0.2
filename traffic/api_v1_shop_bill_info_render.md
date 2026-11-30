# POST `https://oec22-normal-alisg.tokopediax.com/api/v1/shop/bill_info/render`

**Status**: `200`

## Request

```
https://oec22-normal-alisg.tokopediax.com/api/v1/shop/bill_info/render?device_platform=android&os=android&ssmix=a&_rticket=1796008924681&channel=googleplay&aid=1233&app_name=musical_ly&version_code=480002&version_name=48.0.2&manifest_version_code=2024800020&update_version_code=2024800020&ab_version=48.0.2&resolution=1080*2122&dpi=460&device_type=Redmi%20Note%207&device_brand=Xiaomi&language=en&os_api=29&os_version=10&ac=wifi&is_pad=0&current_region=ID&app_type=normal&sys_region=US&last_install_time=1794439807&timezone_name=GMT&residence=ID&app_language=en&timezone_offset=0&host_abi=arm64-v8a&locale=en&ac2=wifi5g&uoo=0&op_region=ID&build_number=48.0.2&region=US&ts=1796008923&iid=7713795597757204242&device_id=7707058164441630216
```

Header penting:

```
x-bd-kmsv: 0
x-ss-req-ticket: 1796008924684
x-tt-pba-encode: 4020
x-tt-token: 036bd6d9c85a6d6bb5bb36457cfba1e692010c9fa91aca2fb6abf27257c423650621a846a74aac2f756f7aafc7b65126ada0acc2088fa24266056cce150f2755fbc896015e5c7f382f76b08647b8006bcc6d64b6d9a9a27758027685bfeec5deb056d--0a4e0a202955f1835343b524c34d32160142c725fe9e0689d7a5cca0dccfd2ea735a78d71220a4b37e9064366e60581f781dcdbf9f19e2efa079e0c38f2f7232e8b64853f1eb1801220674696b746f6b-3.0.1
x-vc-bdturing-sdk-version: 2.4.4.i18n
x-tt-request-tag: n=0;nr=111;bg=0;s=-1;p=0
content-type: application/json; charset=UTF-8
x-ss-stub: 1CF00CB05D4DC509D170B158929B68E1
x-tt-store-region: id
x-tt-store-region-src: uid
x-ss-dp: 1233
x-tt-trace-id: 00-2a7957be106af4f8911ad146085704d1-2a7957be106af4f8-01
user-agent: com.zhiliaoapp.musically/2024800020 (Linux; U; Android 10; en; Redmi Note 7; Build/QKQ1.190910.002; Cronet/TTNetVersion:61c46069 2026-11-11 QuicVersion:11b0c8c6 2026-10-27)
x-argus: qZX+SZbusQYnYfqU7J6f88ABSiBHVTXD+1NvnJdV44KJGt+k6Oypxtrw4ejVQuX67IJDtekmQa0nCnQF2RSwq0rDn/kvqRe9bkEejaWCJ/WTHawyD4PFzqPN9zyeUVP0ulZ42jbWOofLQlIo91sENJ6SHe7cSgrhf2dRQCedSsLIC8a+D7Dqu2SSTDVtFiSYMVaT/iWC+X6HeifOkQsN2o03lCWX6UrEeWRJgBOYiZIzjIBEWNVWXaO99AWUu7M5StvDdB1w/furiEDzFIuY3oeLfI9jm02dqVuUDH9Cd/qP4KbH2Fi+OjlQJWOuSDRzL0rLhTwRzSEp0fvwJLjpwgd1Oe336R1ozt1CkFWATpaH/wkDHRSEDLQ2ITzriC68AajK1arEvuKUc1Dht7cQ1orbNLK3Dlzs1HVwWbx3ToIAhAU3okikwR5I7ROkDq84EEGbffkjFpMy1fbn6NvZ9g1tbKylL++ZoK6pp3XjNjfTZNTiCA4z3uYQrDSQmsfVUnzb0VzPw+9r3MiuO0krKbQTPulDxn/lAi1+PyZsgF96HKL4f0XenWRwp5XCZMfsqpHf7B17Mf0PkP5M3OYauEXBrWnb+gUhMZUbScXNM83evnNbt3dtQdr6JBUdvDGUYEgUHgPWCUsS+jdP4uGM6OOcEBouonBd6mU6mW+N7+IRXQeqFyNhxr3YoqVULf53wFVJc91vDx05u7/QjhcggONScEgy43MuT7LG9+A+OQfDp7bGyc48z2mvEPB/8Q9JZKLvIdmpszL3HDtbQyeSJgiu
x-gorgon: 840460b110008289b16a44800c0bdbd8fb60fd834004b60fa9b4
x-khronos: 1796008924
x-ladon: 6qT2Mb4fZ5OrRPU4k6NtYrGhUiYhlHMCiKQuH5YGG6YTKJTY
x-tts-csid: yNkBAwIACSEACRegR2oAAAD3AAABV/NrEjBNVeFGWSkDjfC/c3jBM/ypWn2E6VOwFmxwdEIlNm8eDJbQMBQ5KaX+c8Fmyvqy9pv5ZIgxc0JDBpJPV8A4oHHq2wbYTLg9OQiA8N4kA8236rkYwrxPt2pyKWP1yjvtZi0HJw+YxaZgTC3yO4kN4dvIHIVLSwPcCx+yR/mfad3XMuc6xM/sTUH+K5WbkOY4VdJCmgtDcAbqIey6bem3ilV/qiP3HkGEmVUf9DtYY0mhKBx8+yJVmAHf/CiWeVwbwntsVfFSVSM4QCGcx8juCwWfWNeD44A0y1VBMKbuythf/J8GDkfuia4M/7bhNbYljIim+adeQ1Kbug0txx1BjIEb81xFVWDxGGhCC75UVfHoeY0ivk8hb53M+sTeBJnPtF9o6gp0fYGZi/w/r8gys9SXs3hmsND0VdYx80vz+Z/NKp/cElw6cCMyQLovJvfCNy1cc034mXcN
```

Body:

```
{"bill_info_server_params":"{\"GiftInfo\":{\"HitGift\":false,\"SkuActivityInfoMap\":{},\"SkuInfoV2\":null,\"SkuInfo\":null,\"GiftProductMeta\":null,\"HasGiftInfo\":false,\"GiftSourceInfo\":null,\"TsMs\":0},\"recommend_info\":{},\"promotion_info\":{\"promotion_business_defined_params\":null,\"specified_promotions\":[],\"buy_one_more_promotion_info\":null,\"use_bonus_redeem_for_cart\":null,\"free_shipping_addon_promotion_info\":null,\"auto_claim_voucher_info\":null,\"unqualified_activity_map\":null},\"cart_info\":null,\"logistics_info\":{\"logistics_service_unclaimed_voucher_map\":{\"71331281978
```

## Response

```
{"code":0,"message":"Ignorable payment error"}
```
