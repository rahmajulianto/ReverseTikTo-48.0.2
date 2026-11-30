# POST `https://oec22-normal-alisg.tokopediax.com/api/v1/mall/voucher_panel/get`

**Status**: `200`

## Request

```
https://oec22-normal-alisg.tokopediax.com/api/v1/mall/voucher_panel/get?mall_extra_info=%7B%22mall_homepage_visited_type%22%3A%221%22%2C%22mall_out_source%22%3A%22homepage_bottom_2tab.in_app%22%7D&diversion_params&source=1&scene=4&device_platform=android&os=android&ssmix=a&_rticket=1796008081259&channel=googleplay&aid=1233&app_name=musical_ly&version_code=480002&version_name=48.0.2&manifest_version_code=2024800020&update_version_code=2024800020&ab_version=48.0.2&resolution=1080*2122&dpi=460&device_type=Redmi%20Note%207&device_brand=Xiaomi&language=en&os_api=29&os_version=10&ac=wifi&is_pad=0&current_region=ID&app_type=normal&sys_region=US&last_install_time=1794439807&timezone_name=GMT&residence=ID&app_language=en&timezone_offset=0&host_abi=arm64-v8a&locale=en&ac2=wifi5g&uoo=0&op_region=ID&build_number=48.0.2&region=US&ts=1796008080&iid=7713795597757204242&device_id=7707058164441630216&tt_ug_shoptab_new=0
```

Header penting:

```
x-bd-kmsv: 0
x-ss-req-ticket: 1796008081263
x-tt-pba-encode: 4020
x-tt-referer: https://lf16-gecko-source.tiktokcdn.com/obj/byte-gurd-source-sg/tiktok/fe/live/tiktok_ecom_hybrid_mall/sea_operation_ttml/sea_operation_ttml/template.sea.js
x-tt-token: 036bd6d9c85a6d6bb5bb36457cfba1e692010c9fa91aca2fb6abf27257c423650621a846a74aac2f756f7aafc7b65126ada0acc2088fa24266056cce150f2755fbc896015e5c7f382f76b08647b8006bcc6d64b6d9a9a27758027685bfeec5deb056d--0a4e0a202955f1835343b524c34d32160142c725fe9e0689d7a5cca0dccfd2ea735a78d71220a4b37e9064366e60581f781dcdbf9f19e2efa079e0c38f2f7232e8b64853f1eb1801220674696b746f6b-3.0.1
x-vc-bdturing-sdk-version: 2.4.4.i18n
x-tt-request-tag: n=0;nr=0;bg=0;s=-1;p=0
content-type: application/json
x-ss-stub: D41D8CD98F00B204E9800998ECF8427E
x-tt-store-region: id
x-tt-store-region-src: uid
x-ss-dp: 1233
x-tt-trace-id: 00-2a6c7925106af4f8911ad14608ed04d1-2a6c7925106af4f8-01
user-agent: com.zhiliaoapp.musically/2024800020 (Linux; U; Android 10; en; Redmi Note 7; Build/QKQ1.190910.002; Cronet/TTNetVersion:61c46069 2026-11-11 QuicVersion:11b0c8c6 2026-10-27)
x-argus: hFXb18vQPk0BKo85Hgt3onQ51KdbFu8oYitVSS+JtGmftqohqFOVnMu7cflwISbeoSYjsMZIol+szsYYuqi5wIpBiNjYjdl8M8EYj/T+7EjXJNOW8VXhJs6zQYOKsDxd9jC9yXg6XnnDfVNpksZslewQ2YDw2X2/7iJVrwgLWKUvKlPMTEhmNmsPII3+NDKIW0k757dqLMjAk6/Fje1qV/TxzZ16C/f/lbGtAKmGayxlSbErRMs6wLcHe95ZDHHy2LzdQBGc/x5DxaZ+/72pptzwSjQ2OnS+GdV9vJKaL00RZE3V/PwIDBJisrs5xFkytdIptAzzt5YFk7Kxzkr6fJgKHkOhLqkaCobAaQvpjxwh60jH0Jsio5RxdavVN1wl863MTSeBi1nIAafa2ZeD/cnMhqVnu6ixiTJUmx58pZVt2XsXL9qNSe81ra96Tu92wt3RonSTrnsFlIE3xOzoyAZWDdOPhfX/NuYF0pXQLTHNE+jTdVxox5FyPTGcyggnvyZPCUXOO60neyw2fdIT0Vdl3jdLuLFngLBR+JjDUAlB8eiEtmDrNIMr0gQ393MqVE1SJHDcuupwwl2Hvxqoci9v7eboy0qV+8purLdAMCoAGrA57Y1/xkddR7aTeesAqubRBPcUsypZUNgiAzCgBeSYCzxImszUMkVu0Ef/7Rbcwkzg7CZ/rFcF6nsbXSoc/Uw28acDpatFqyzW/Voj5NH5FbxCij+IAtiv2fwbQa1+fiy24+7zETMLDD4oJrIfNWk=
x-gorgon: 8404404c1000eef2d4949efcf94dc51274dbc8c18ea2377be175
x-khronos: 1796008081
x-ladon: QraWDnkVC/hWfH9NV893c1tRlOueDaVrX4xEyJdFeRxCtDZL
x-tts-csid: yNkBAwIACSMACUiXmT4AAAARAAABVI19y2+9sX8qpW44fyKLK0DEZ9P4umI7vkSrFi9rwrKbI/QbL97vOB8RV7/TME3WOJgNv78/ysGI7ybllmY7Rb5Ti088HUOhJn8C6Y3afrXQkNxgUFeXr1CfpdmVWkRbtauBXgw/dHaIcp70LNR5UUy02tN0ujxz1/Z4TkDiKLkX4H5kWApcNA2FJwHEOhw0xHqv2PCUFbQR51gqcq+V3UEEMfNqbJHh2nhGZNaqNG68mdNkUSYUeNLAmjixp8J1VE7lsgtvIjxAnFTMe1iN0bN6zzs/Bb9zDm6aVVWEZygg7iPIkrg0OjWIbYi1RU0ic/1i3lukFYpWLS0nbUL6VTGSFkvcIdKxVV1odGVaF9CCke9pZHrF3yehkyx41UPsk8otXua264P/rtvOf9BSMAaPcFP59leWBHOc1T+CqQ0vEZYOvAZJDxAWU3mmkZ0452n/mVycJ+FR
```

## Response

```
{"code":0,"message":"success","data":{"vouchers":[{"voucher_id":"","voucher_type_id":"7712414562410792724","status":0,"cost_type":2,"cost_role":2,"reduction_type":1,"claim_user_type":2,"use_limit_type":0,"claim_time":0,"usable_start_time":0,"usable_end_time":0,"main_order_id":"","face_value":"","voucher_business_type":"0","cost_role_id":"3301835","vap_schema_type":0,"background":{"height":800,"width":800,"uri":"tos-alisg-i-aphluv4xwc-sg/0647091d27dd0971d171285203377efc.png","url_list":["https://p16-oec-sg.ibyteimg.com/tos-alisg-i-aphluv4xwc-sg/0647091d27dd0971d171285203377efc.png~tplv-aphluv4xwc-resize-png:800:800.png?dr=15580\u0026t=555f072d\u0026ps=933b5bde\u0026shp=588ee7be\u0026shcp=9b759fb9\u0026idc=my\u0026from=1485760446","https://p19-oec-sg.ibyteimg.com/tos-alisg-i-aphluv4xwc-sg/0647091d27dd0971d171285203377efc.png~tplv-aphluv4xwc-resize-png:800:800.png?dr=15580\u0026t=555f072d\u
```
