# POST `https://oec22-normal-alisg.tokopediax.com/api/v1/promotion/voucher/claim`

**Status**: `200`

## Request

```
https://oec22-normal-alisg.tokopediax.com/api/v1/promotion/voucher/claim?device_platform=android&os=android&ssmix=a&_rticket=1796008663359&channel=googleplay&aid=1233&app_name=musical_ly&version_code=480002&version_name=48.0.2&manifest_version_code=2024800020&update_version_code=2024800020&ab_version=48.0.2&resolution=1080*2122&dpi=460&device_type=Redmi%20Note%207&device_brand=Xiaomi&language=en&os_api=29&os_version=10&ac=wifi&is_pad=0&current_region=ID&app_type=normal&sys_region=US&last_install_time=1794439807&timezone_name=GMT&residence=ID&app_language=en&timezone_offset=0&host_abi=arm64-v8a&locale=en&ac2=wifi5g&uoo=0&op_region=ID&build_number=48.0.2&region=US&ts=1796008662&iid=7713795597757204242&device_id=7707058164441630216
```

Header penting:

```
x-bd-kmsv: 0
x-ss-req-ticket: 1796008663363
x-tt-pba-encode: 4020
x-tt-referer: https://lf16-gecko-source.tiktokcdn.com/obj/byte-gurd-source-sg/tiktok/fe/live/tiktok_ecom_hybrid_mall/sea_operation_ttml/sea_operation_ttml/template.sea.js
x-tt-token: 036bd6d9c85a6d6bb5bb36457cfba1e692010c9fa91aca2fb6abf27257c423650621a846a74aac2f756f7aafc7b65126ada0acc2088fa24266056cce150f2755fbc896015e5c7f382f76b08647b8006bcc6d64b6d9a9a27758027685bfeec5deb056d--0a4e0a202955f1835343b524c34d32160142c725fe9e0689d7a5cca0dccfd2ea735a78d71220a4b37e9064366e60581f781dcdbf9f19e2efa079e0c38f2f7232e8b64853f1eb1801220674696b746f6b-3.0.1
x-vc-bdturing-sdk-version: 2.4.4.i18n
x-tt-request-tag: n=0;nr=111;bg=0;s=-1;p=0
content-type: application/json
x-ss-stub: 13F84C5A318A44E4B765EFBAFC54E269
x-tt-store-region: id
x-tt-store-region-src: uid
x-ss-dp: 1233
x-tt-trace-id: 00-2a755af4106af4f8911ad146088f04d1-2a755af4106af4f8-01
user-agent: com.zhiliaoapp.musically/2024800020 (Linux; U; Android 10; en; Redmi Note 7; Build/QKQ1.190910.002; Cronet/TTNetVersion:61c46069 2026-11-11 QuicVersion:11b0c8c6 2026-10-27)
x-argus: B7CZXFwasgFZDY+oDefdo59w8rAflI2Tr7ldhLCCJpH7cCZIX1rLfTBAzdrjY6bqlZ3nTcmHRvnHGdlkOxJQSoSiGRztZc47cH0ye7bBUgrLS4+fylaPfoYYMO5qthBy4EvbMeRqx0XKx1x5XHxHtGcCRzT698ZJJqlPt+I/M2etlnZIp9QgGoopfcQfd4hNy+abwQ/krv5VnoOzyU+fmL8VAePfV9lsp6fIyM69wPPuLDu0vrjwtjN9HH8lro8VVTs+Mcg4RIEiuf6MGPXFbEGupxr8R02LLE0ZwlUu/VGEXP2ZW7k+kCFjWT92bqLaYASGyIUTejE8Pqlt2PVJ88r4K2NLxoAkG+4FVMALp3FbASmd7j30wjYdmPwq9FP2IGu9ksHJ+d/f7eUU4McbNZRXdoTgyejXBnC2zNpDCA8pq23CFrd4L1jE46/nNTwA6Lt9wjaewYNI4sCZ5hYWsAx7QFqcBWLad6gvD4FgUb3ww1qQV3MryeExfDbuILuXRoSPie3thqUOEzWYJdNmmzThH0JSsToDd/KLP2GOER76cOlEVukB/YYYwn27KVIaxFSepOoFKjt1SBVuGyrHLBJy+7kj2CxszDDeEAsGTIBpFhHW7fG5MVMEvBQi1JhcgYxa8W2VQtbT8IzZluZ21R93ysrDmmwb/YT0q3YmvwqNyphX6Pqn7G2+jcUI0otgDakpe4QdGZW1lQlc3UCp/tyJBLxxcsFPnxFkUCMX2QX7ZDwIJtDEbWMGdJ0MfkTVW92womFu2uemUE2EUMEGpg1b
x-gorgon: 8404c0ea1000635d80fb44b8af131213da06a31afeb0d0400117
x-khronos: 1796008663
x-ladon: 9fqjanSloFqeGwDAynspTogZqOsH4X1yk2OFgdu4rSKaefTB
x-tts-csid: yNkBAwIACTMACQcdRU0AAAC1AAABV4AcyOaIsq99hWJ+rj/AEfmZN2mc25lAyWSbb/NRxGll+De26LHnLiwIoa5SlKayaCppRCA8HIFlvcTEySW8QONMIXriedLIQCXfcHmmX8LA++2ptz0nEH2/SeP5Q6RlHX4IjPBK1BBcxySMNrqshV55c0Hnfo1kmeHQycD+ApaTR0dtyOIp0HoMXTkSPW3lIMRfBpB1B+Gv9vawxIp/74gGY8aUbR/2sznijGNnvfM1cwPeEz1R38p5QM69RTAQr9lefu4UiiGu7EhpySMBCVNxfi8QnAroHXwF45OiKshGV2PFKl2bTO9LrBpQh4949nZjMcTgBnPNbdLtiFbSjI+/PYclXmT3ZPrHijX2kpADt7BVvwFeKSOBBQoJ4lrYz/AXxc1TN1cW0r3jMxVy4RB0YRZii2yCp7q2F6MO02nXP70USgns7i3VRW9Dg4CHuSaEc5uXRmqmUrDn
```

Body:

```
{"voucher_type_ids":"7713486999704848129,7713486999705093889,7713224071254001409,7713224071253739265,7713486999705011969,7713486999705028353,7713224071253935873,7713765739290724102,7713224071253952257,7713486999704995585,7713121241800394497,7713121241800296193,7713224071253870337,7713486999704930049,7713486999704946433,7713224071253886721,7713121241800378113,7713121241800279809","traffic_source":6,"request_source":13,"bcm_coupon_id":"d094067d46718c1909620a3682a0f9ec,a0e38457d09ccc7015750cac390b59d6,0705ae90ec68a3db67c3edd12a90b945,45b5cf0016ff87162f72e10f45546ba1,282deed7b9afa14dceb6401db241f1
```

## Response

```
{"code":0,"message":"","data":{"succeed_vouchers":{"7713224071253886721":{"voucher_id":"7713798379416176392","voucher_type_id":"7713224071253886721","status":1,"cost_type":1,"cost_role":3,"reduction_type":2,"claim_user_type":1,"use_limit_type":2,"claim_time":1796008663,"usable_start_time":1796007600,"usable_end_time":1796083200,"main_order_id":"","face_value":"17","voucher_business_type":"1","cost_role_id":"1525653","vap_schema_type":1,"background":{"height":800,"width":800,"uri":"tos-alisg-i-aphluv4xwc-sg/5a2a729e32636788ea4ed9cc5a314e01.png","url_list":["https://p16-oec-sg.ibyteimg.com/tos-alisg-i-aphluv4xwc-sg/5a2a729e32636788ea4ed9cc5a314e01.png~tplv-aphluv4xwc-resize-png:800:800.png?dr=15580&t=555f072d&ps=933b5bde&shp=33586efc&shcp=9b759fb9&idc=my&from=861433596","https://p19-oec-sg.ibyteimg.com/tos-alisg-i-aphluv4xwc-sg/5a2a729e32636788ea4ed9cc5a314e01.png~tplv-aphluv4xwc-resize-pn
```
