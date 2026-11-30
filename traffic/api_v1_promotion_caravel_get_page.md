# POST `https://oec22-normal-alisg.tokopediax.com/api/v1/promotion/caravel/get_page`

**Status**: `200`

## Request

```
https://oec22-normal-alisg.tokopediax.com/api/v1/promotion/caravel/get_page?request_tag_from=lynx&device_platform=android&os=android&ssmix=a&_rticket=1796009019388&channel=googleplay&aid=1233&app_name=musical_ly&version_code=480002&version_name=48.0.2&manifest_version_code=2024800020&update_version_code=2024800020&ab_version=48.0.2&resolution=1080*2122&dpi=460&device_type=Redmi%20Note%207&device_brand=Xiaomi&language=en&os_api=29&os_version=10&ac=wifi&is_pad=0&current_region=ID&app_type=normal&sys_region=US&last_install_time=1794439807&timezone_name=GMT&residence=ID&app_language=en&timezone_offset=0&host_abi=arm64-v8a&locale=en&ac2=wifi5g&uoo=0&op_region=ID&build_number=48.0.2&region=US&ts=1796009018&iid=7713795597757204242&device_id=7707058164441630216
```

Header penting:

```
x-bd-kmsv: 0
x-ss-req-ticket: 1796009019393
x-tt-pba-encode: 4020
x-tt-referer: https://sf-teko-source.tiktokcdn.com/obj/tiktok-teko-source-sg/tiktok/teko/resource/tiktok_ecom_caravel_lynx_page/tiktok/template.js
x-tt-token: 036bd6d9c85a6d6bb5bb36457cfba1e692010c9fa91aca2fb6abf27257c423650621a846a74aac2f756f7aafc7b65126ada0acc2088fa24266056cce150f2755fbc896015e5c7f382f76b08647b8006bcc6d64b6d9a9a27758027685bfeec5deb056d--0a4e0a202955f1835343b524c34d32160142c725fe9e0689d7a5cca0dccfd2ea735a78d71220a4b37e9064366e60581f781dcdbf9f19e2efa079e0c38f2f7232e8b64853f1eb1801220674696b746f6b-3.0.1
x-vc-bdturing-sdk-version: 2.4.4.i18n
x-tt-request-tag: n=0;nr=111;bg=0;s=-1;p=0
content-type: application/json
x-ss-stub: 5D418C2BB3992151264FFE78F97CF79D
x-tt-store-region: id
x-tt-store-region-src: uid
x-ss-dp: 1233
x-tt-trace-id: 00-2a7ac9b1106af4f8911ad146089304d1-2a7ac9b1106af4f8-01
user-agent: com.zhiliaoapp.musically/2024800020 (Linux; U; Android 10; en; Redmi Note 7; Build/QKQ1.190910.002; Cronet/TTNetVersion:61c46069 2026-11-11 QuicVersion:11b0c8c6 2026-10-27)
x-argus: hcpU9soJ0esZy7tF0aqu25H/deaoa2jyAQf6DjnhzAKPQ2SD9z59blAqb+b7ZoHkOvs3ZhCITWRZwRvT5Gn6acavZFOJ0s5pea5Nf3e5vOG+jTYO6UTRG9JXszGZE3iKvlcafu3tz+lZvqfI/63W05m+c9PyA5GIxTApa2IEsOtR6XwJqZuFpQnBppJHq1yGlBhbszwr3NDKRYJHc1qzj0yAu1ywlRDNOcvyFMPvABGta0rL5HB1I6Wku7YVTaCANsuwzeP+LPUJwC/QKVb9FQar4MgVWMuJIJ11CvOnXKv6Mp5mYpUT8YI1XzQP02nF9SqwMoHZ+HkY6c05MJnBreQcfInUVaj4bjzK1AfEjp6vpTJQAyDLAwxZdCfdaPPXvWZqkDd/emrPS2mJq7M/8dk37aQwJ5koDt38hnpoq0mgpnxVA7x0GpG2L6kvy064aCJfFWR7MUe1670hdg0owwPnQajgeG6Sezk0dtG+a/tuWmHF/6HaYgzwMznd82l+6u9kxG8y0m2lcBe2ThNoMsNg8l8D1klspcaAbpdebUhVdYkvTVNUILP6L7okSrXT0jM/hNxBCMy6hIyJasoVEakIFikp70fbfgLhE+ODI8ZJun1DnpUsIPmfzQ9kbBC3SHZ82Vmwsb2xVIFR+S1IFxBRiWYHabGXxpGfrjGkoERZAGOS4Em2Quo9R0PcNNQkkNj/5dp901NEOVxXR7n/ex6w6ikRgVxwLs3dtd3u8scyAdajF/SpbBf9BGQrOTfRmuCXh+qcvpzm/i4hUaHEiQr/
x-gorgon: 840400d810009672965a593342602745f72c2a1fcc8bfe1d789f
x-khronos: 1796009019
x-ladon: GzErMJvLV9Cr1cRBbOG1ymPd8ma+WNH9QXCdrbPX3Norarrh
x-tts-csid: yNkBAwIACSMACUUFxzgAAAEBAAABV8QiqZQwY3/JDHClJsRHET/AP8OD2sHiS4LAw6AD8HVfM9ooUOJFBdkc0LWBk4h7xYTDQjeYghr9/qvZB/FVin9dhE0vYasx11uYWYLFwSmY3KxtDfnEQaKxOaK/wFVqESEAS/PX6YFb0TulE3BkTgTzY8+2xYAL7CYmP1J8gCw5jh/3cMRCIsiC+8HIBMK5uauRXrcxHZbaCriUCo/B7VvVwLT3luDZd6xClBLxP0TvX3mH8PkBQ+mj3vWp+v1z5cmGIRne8w161SoMBfUh6SKAS2g6oBQVYhQUGJJVPE/xQu63oImTpJfYrY475LUNzFgsTliziaO7BpsfRdyYXh7fX4ecFUdekJ/IQDxM8Fi8t64e3vp7U9rYiykMGC/nhYeH0Ayydi+A6tVwWdQBZ3DiJFyFRm6i7lFp+kBWgMQDf+lVHVO5qAR615gvvqum4EzW2MFjuglrxZ30
```

Body:

```
{"request_config":{"external_channel":"shoptabPendant","need_first_load_data":false,"exposure_product_ids":[]},"construction_id":"7709705037576193793","component_info":[{"component_type":10,"get_products_param":{"cursor":0,"request_from":1,"need_filter_option":false,"show_strikethrough_filter":true,"count":25,"filter_params":[],"use_new_promotion":true,"sort_param":{},"product_image_type":1},"delivery_source_from":1,"component_id":"2fmplwjnd5x","use_component_data_list":true,"link_with_entrance":true,"plan_id":"7392973025370507009"}],"page_param":{"page_id":"7712474066361304839","page_render_m
```

## Response

```
{"code":0,"message":"success","data":{"page_info":{"page_id":"7712474066361304839","page_name":"Nov Gajian Sale Normal 2","page_status":2},"component_data_map":{},"component_data_list":[{"code":0,"message":"success","component_id":"2fmplwjnd5x","component_type":10,"products_data":{"products":[{"product_id":"1736913448162395637","status":1,"seller":{"seller_id":"7494816091757185525","name":"Kebutuhan Rumahku.Id","shop_link":"aweme://ec/store?sellerId=7494816091757185525&url_maker=shop_schema_sdk&store_page_version=3"},"product_base":{"title":"Aneka Kopi ABC Kopi Susu, Kapal Api, White Koffie, Indocaffe, Good Day merah- Varian Minuman Instan Berkualitas Tinggi Coffee","images":[{"height":720,"width":720,"uri":"tos-alisg-i-aphluv4xwc-sg/0000b05e6e334b748f3d7788acfdc037","url_list":["https://p16-oec-sg.ibyteimg.com/tos-alisg-i-aphluv4xwc-sg/0000b05e6e334b748f3d7788acfdc037~tplv-aphluv4xwc-cr
```
