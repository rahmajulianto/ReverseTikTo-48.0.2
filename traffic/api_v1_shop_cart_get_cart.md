# POST `https://oec22-normal-alisg.tokopediax.com/api/v1/shop/cart/get_cart`

**Status**: `200`

## Request

```
https://oec22-normal-alisg.tokopediax.com/api/v1/shop/cart/get_cart?device_platform=android&os=android&ssmix=a&_rticket=1796008647930&channel=googleplay&aid=1233&app_name=musical_ly&version_code=480002&version_name=48.0.2&manifest_version_code=2024800020&update_version_code=2024800020&ab_version=48.0.2&resolution=1080*2122&dpi=460&device_type=Redmi%20Note%207&device_brand=Xiaomi&language=en&os_api=29&os_version=10&ac=wifi&is_pad=0&current_region=ID&app_type=normal&sys_region=US&last_install_time=1794439807&timezone_name=GMT&residence=ID&app_language=en&timezone_offset=0&host_abi=arm64-v8a&locale=en&ac2=wifi5g&uoo=0&op_region=ID&build_number=48.0.2&region=US&ts=1796008647&iid=7713795597757204242&device_id=7707058164441630216
```

Header penting:

```
x-traceparent: 03-1decf0a12fe4774613fd02cf90985f74-2eda3c4b125a2df0-00
x-bd-kmsv: 0
x-ss-req-ticket: 1796008647937
x-tt-pba-encode: 4020
x-tt-referer: https://lf19-gecko-source.tiktokcdn.com/obj/byte-gurd-source-sg/tiktok/fe/live/tiktok_ecommerce_shop_sea/pages/shop-store-page-sea/template.js
x-tt-token: 036bd6d9c85a6d6bb5bb36457cfba1e692010c9fa91aca2fb6abf27257c423650621a846a74aac2f756f7aafc7b65126ada0acc2088fa24266056cce150f2755fbc896015e5c7f382f76b08647b8006bcc6d64b6d9a9a27758027685bfeec5deb056d--0a4e0a202955f1835343b524c34d32160142c725fe9e0689d7a5cca0dccfd2ea735a78d71220a4b37e9064366e60581f781dcdbf9f19e2efa079e0c38f2f7232e8b64853f1eb1801220674696b746f6b-3.0.1
x-vc-bdturing-sdk-version: 2.4.4.i18n
x-tt-request-tag: n=0;nr=111;bg=0;s=-1;p=0
content-type: application/json
x-ss-stub: 8F813AB35F606A902F5E3C4958CCAA45
x-bd-content-encoding: zstd
x-tt-store-region: id
x-tt-store-region-src: uid
x-ss-dp: 1233
x-tt-trace-id: 00-2a751ebe106af4f8911ad146088304d1-2a751ebe106af4f8-01
user-agent: com.zhiliaoapp.musically/2024800020 (Linux; U; Android 10; en; Redmi Note 7; Build/QKQ1.190910.002; Cronet/TTNetVersion:61c46069 2026-11-11 QuicVersion:11b0c8c6 2026-10-27)
x-argus: qAwix8va+DkhWzp4vcsooTUlGRgNro0vFq4XfrZf1JF+wu3CWlkGkhp2IO22pZp/ycPeCi3aQCSvo0SI01jBPV9taR8S6zYynGypPkTDrszwXRJkBXmoyzxHJ/pItAupZ1LNo2C9FjXEZj2GxH9It9oC8qSJ3RHp1430Kjkqeq+ImFq5BZGg2URytI+dhhNQpohrMJz5wGKmf0dBkKKDxQFjPZbY6nbL+NFYWp5pjvUreWTTZUqMVOiJQQVu/XcmQb/2XsQEnoUfbHJQeiv+QbPN7kum4kocF2xEmVoIBDx5ASBk+rQuZWr//V4kfErwXkxDzkjibOey8PWnZyx1nV6pPsfuJk6dfkN//44RvKd4zlpoC3bfI0DiYGylr0IXODUXMuh1cIVj3pmZa8KRrNtJia090YYPi5ZQTHSJXAG3Is8F1o24vadrJQxTzjm8IAcsTlq/EtEB2hZBDac8hzjClzO9AjTNfl0/H3OeLAdISZjrmFRAYqnS0KKcjkjnt9WFvIwY951mZcnSlY8nStpXG0Yx1a8LOY/CFm1d41Fg6AcAo2+8AzGZhW1l/7JRdk4lX+HhVzRW4IiSPrjEyLDLjKEd1SvjwJIcbOWTRxf54cPsQ1JU2jtlPcuzEfjYjTlVg4V/KV86VGbdrfgRXGCQ+f0UsJZwlk08/EP0cZx+RVDKqYd9OdY5XP9t6rSFljGhMUY/PI9D++oFGm/wk+HW2SJZON57cIA2OWTchUKzValjjdTLUF5Kim92yo3jcdqaFgCw/K9nLABkOsjy3Ur1
x-gorgon: 8404e06d1000b5da5ad8640c86e53ec286efe6c343e3fd043062
x-khronos: 1796008648
x-ladon: XoFFKdePKdD0zoIUQWD5fTNO2yVg/hRbwvVjqh31o7LiR1W/
x-tts-csid: yNkBAwIACZgACVEQm6gAAACmAAABVxR/ZrtVfDq13miVEDk5aXn67pQ/FRYlcIZ7kKYHCVSgZSutjNEnHOA18bO68WL4mzOPNN00V7szA9/bBT4Vnt7QNwuIJJbRchsZpoZIqhf4LQlZKdCwy+f4n8RPm6JQ+M0VgzOAvi+xfCAqV/1Hp4WWbi2mud1+Km6uKk3sKHaqKjvxXwqF2p1bj3cIZUo/2LrictoGK4eFRk+HEegoVWRpWPQtadTlWbh3MnR3I7EHTvsmbJHbUHxos4lPxGIWtC6g/KJBahBSAW9HCfJQYWEDoFsFb4slgnB0UAT3gTGHhl/keOi1/YGvo/VW52wnKcuozLcJRaSmCi06Nxe3t+fsHsjR15AVFpxF3qqeaS1GFiqEIogtdDmCsydFFXynFpQBaP4VfpItLAWMm89qcBbERbQlKBLmHH99WQTTXq1sm+fuQz9B+kGtUxRUaleWc336P+khIeysw+dd
```

Body:

```
KLUv/WBrCOUbANbvhyFAS/Uby2i0cHvRKEZiTLyImJDLNsJYK4vuzk6XCKuiABN7AH4AfwAHGRtBPQ6tsdNM1G3WEW9qhdMJUaV+9BV8japS/762V2oZmv1ptsNIp44eXGMrhm1WevRN/bx+6TGCa+xSHMfzetT/bRaKvRCfNQocQbNfY9QOKTVrw3g4PPprOEW/WelOYe2vNB66xjUKCJqtUGzJP/bTBxvyhx55XYbSPx1FT5KI+CbpwWl6LePxvGctzf/5uDQTT83oUU+joqMXqf+TqtOpMBZjdrwwK4xbDRT7AD76jsMQIYehWccx1mELwo9LTxI066yxCIKsxosla7m2MMIgziOjsWZ9WjyFoNfUF9RDvVJd13GMOfjgY63TrCNnrNQV7dCE68xLQRKG13r4oCOkQ+kUQDqCuvQFdQqhgBuzJM4xxiiLGYa5RfCQgiad2unUCUifVwZprq3FqKqFGvYruGzISLIWXlzCjlFYshgvjRduzG0thTGD5CJyqJ9iypbg87zvGltGRKSzK/RWiAenU9XQ0AA5YV4JzdDRlMQ5eBzsGHsB1VbQ80RBVS0OWWspisKMoizJaqsx
```

## Response

```
{"code":0,"data":{"shop_cards":[{"seller_id":"7494083711521031444","warehouse_id":"","seller":{"seller_id":"7494083711521031444","name":"sri.rejeki","avatar":{"height":200,"width":200,"uri":"tos-maliva-i-o3syd03w52-us/a0499006116a47deb9f66d838557359d","url_list":["https://p16-oec-va.ibyteimg.com/tos-maliva-i-o3syd03w52-us/a0499006116a47deb9f66d838557359d~tplv-o3syd03w52-resize-webp:200:200.webp?dr=15582\u0026t=555f072d\u0026ps=933b5bde\u0026shp=3e13d5f0\u0026shcp=9b759fb9\u0026idc=my\u0026from=1041487344","https://p19-oec-va.ibyteimg.com/tos-maliva-i-o3syd03w52-us/a0499006116a47deb9f66d838557359d~tplv-o3syd03w52-resize-webp:200:200.webp?dr=15582\u0026t=555f072d\u0026ps=933b5bde\u0026shp=3e13d5f0\u0026shcp=9b759fb9\u0026idc=my\u0026from=1041487344"]},"rating":"4.6","im_schema":"aweme://chat/launchchat?uid=6873352570049676289\u0026enter_from=order_detail","status":2,"seller_location":"ID",
```
