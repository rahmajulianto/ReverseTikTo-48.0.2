# GET `https://oec22-normal-alisg.tokopediax.com/api/v1/promotion/voucher/list`

**Status**: `200`

## Request

```
https://oec22-normal-alisg.tokopediax.com/api/v1/promotion/voucher/list?status=3&offset=0&count=10&voucher_filter_type=0&voucher_page_version=1&insertion_voucher_ids_str&&request_tag_from=h5&device_platform=android&os=android&ssmix=a&_rticket=1796008761778&channel=googleplay&aid=1233&app_name=musical_ly&version_code=480002&version_name=48.0.2&manifest_version_code=2024800020&update_version_code=2024800020&ab_version=48.0.2&resolution=1080*2122&dpi=460&device_type=Redmi%20Note%207&device_brand=Xiaomi&language=en&os_api=29&os_version=10&ac=wifi&is_pad=0&current_region=ID&app_type=normal&sys_region=US&last_install_time=1794439807&timezone_name=GMT&residence=ID&app_language=en&timezone_offset=0&host_abi=arm64-v8a&locale=en&ac2=wifi5g&uoo=0&op_region=ID&build_number=48.0.2&region=US&ts=1796008760&iid=7713795597757204242&device_id=7707058164441630216
```

Header penting:

```
x-bd-kmsv: 0
x-ss-req-ticket: 1796008761785
content-type: application/json
x-tt-pba-encode: 4020
x-tt-referer: https://oec-api.tiktokv.com/view/fe_tiktok_ecommerce_voucher/index.html
x-tt-token: 036bd6d9c85a6d6bb5bb36457cfba1e692010c9fa91aca2fb6abf27257c423650621a846a74aac2f756f7aafc7b65126ada0acc2088fa24266056cce150f2755fbc896015e5c7f382f76b08647b8006bcc6d64b6d9a9a27758027685bfeec5deb056d--0a4e0a202955f1835343b524c34d32160142c725fe9e0689d7a5cca0dccfd2ea735a78d71220a4b37e9064366e60581f781dcdbf9f19e2efa079e0c38f2f7232e8b64853f1eb1801220674696b746f6b-3.0.1
x-vc-bdturing-sdk-version: 2.4.4.i18n
x-tt-request-tag: n=0;nr=111;bg=0;s=-1;p=0
x-tt-store-region: id
x-tt-store-region-src: uid
x-ss-dp: 1233
x-tt-trace-id: 00-2a76db6f106af4f8911ad146088704d1-2a76db6f106af4f8-01
user-agent: com.zhiliaoapp.musically/2024800020 (Linux; U; Android 10; en; Redmi Note 7; Build/QKQ1.190910.002; Cronet/TTNetVersion:61c46069 2026-11-11 QuicVersion:11b0c8c6 2026-10-27)
x-argus: DNs1Py1I1nG+ukPJSBYe5qeW6i5TGC7YVETIBgUEk3LUueLK8renkX4+3mbxFtiiGujP6jOR3bBPLEt0hyAsFLFLikfMjIn9Lo8qT0kb7QGtRZKLJQ+uYMHJqkMYu++gi6Ieb6qDNEI43wTh6WphSmNdh9dn3ol9t7QpkU3cUcE9q2YnCBEJQLvtntNYg0A32EYtD4qIvG887Qq8xEPqc5sqJrMSzVZelXNX/f59lAaMtAPpwb2CHOB69QlQUJuqD3m1l4ob6znIumlgIDsbawz3/rc5bEL6Hmb1P1w5pzA7DDkgr+5njlp6lzigNjOiO5hunyHSFy4vER6cRpFZAKLXdwgZq5Cm26ZD7MlUvCndSOcpE5KgwDXY47LRHRYTZUezUw9GFcHZQRXMVm9wlChlnYb7kR30C0z2kyK182DX0om+RLffmTZwWKSe5gBcGeBNP3gxg9Mt9SrMZo+fmF6es14BRqPb4gPqUN/EDpRxLnzrocK0g70qi9LkQ3EKWHWXT1znZC+RGwsbckH4jxgQbh5mBJaoNCpxRD2MZFFCpCeUwF27ikLmAO80nHzPvphW4TFsg6G1Em+3YjssX/Blje1MxTey3pirM33NhRRKterFfr0Qg2SHUxk8I3y9KOjBJXVOqeBVbFaT4xk90PuHJZDlgJtUcZ5Xx+YkaNMidg8Zzlj5RVNEAtTctfXSzsqxSSv64hvn6DgMyBvfzSawTdZAHs2jNr0Mq7qSFLSULzCd5Xq7mPwC5lXVslOsUrqu5aIz7kXcTP8SixfRIiqb
x-gorgon: 8404c029100068514781eaa68543626057379aa627341e0fdad5
x-khronos: 1796008762
x-ladon: DDcYSJa62dYiC6dFYvxJTiSJltK+9LiXLGy4UWKTmHTW8Jff
x-tts-csid: yNkBAwIACWEACRqKwr8AAADHAAABVwtqf9PL0shn26LQrCqEYEuOUVy3X6r4FITkhPPhqUl5KfckvHDo0CHdTZYqkoFPnGufYAxOKfdZYSLcEyqq+4JfwgMyMMNPOkUsZ6CW+hjZ7D1nHHR6ga9NiGxQSnw1c+/MjBUBUQqOeJKuqR4cutZpbNyKJa3fOdOga9SBWXywBT7zmrz28TnG55rtSEjEKxF2hkK85MX9Y+KJ4l1wxz9XycJPGQmiESovYDAC5WZeZoXofJcfJAwrm0cNrLnP4qgcpvmaObBY69JpoTZcj0fbUzmhdVyM2Ml+UxXUlNIS2EOYp2n4w9KXXMeB9frvktYOD81/ctr7obh03lgMsBtIJjB2Qd9U5qHmWMyaAh6z/EWrlcl8u1rOAlMgelDpoOvczXQVAZc1Qy4wGmdMHpaxnUjtlURCcL79mWZMq5BAh9M0gR3cWldvouvxGycxoWnrah0S5CQHvc8u
```

## Response

```
{"code":0,"message":"success","data":{"vouchers":[{"voucher_id":"7710603792878012178","voucher_type_id":"7708720286520067848","status":3,"cost_type":1,"cost_role":2,"reduction_type":1,"claim_user_type":2,"use_limit_type":0,"claim_time":1795264857,"usable_start_time":1795264857,"usable_end_time":1795280400,"main_order_id":"","face_value":"30000","voucher_business_type":"0","cost_role_id":"2603771","vap_schema_type":0,"background":{"height":800,"width":800,"uri":"tos-alisg-i-aphluv4xwc-sg/67f8e8cc0d3ccf15d1348b8702bd5efa.png","url_list":["https://p16-oec-sg.ibyteimg.com/tos-alisg-i-aphluv4xwc-sg/67f8e8cc0d3ccf15d1348b8702bd5efa.png~tplv-aphluv4xwc-resize-png:800:800.png?dr=15580\u0026t=555f072d\u0026ps=933b5bde\u0026shp=fac81ece\u0026shcp=9b759fb9\u0026idc=my\u0026from=4207419086","https://p19-oec-sg.ibyteimg.com/tos-alisg-i-aphluv4xwc-sg/67f8e8cc0d3ccf15d1348b8702bd5efa.png~tplv-aphluv4xw
```
