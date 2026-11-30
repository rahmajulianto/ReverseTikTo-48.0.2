# POST https://oec22-normal-alisg.tokopediax.com/api/v1/promotion/voucher/claim

- **Status**: 200
- **URL**: `https://oec22-normal-alisg.tokopediax.com/api/v1/promotion/voucher/claim?device_platform=android&os=android&ssmix=a&_rticket=1796008663359&channel=googleplay&aid=1233&app_name=musical_ly&version_code=480002&version_name=48.0.2&manifest_version_code=2024800020&update_version_code=2024800020&ab_version=48.0.2&resolution=1080*2122&dpi=460&device_type=Redmi%20Note%207&device_brand=Xiaomi&language=en&os_api=29&os_version=10&ac=wifi&is_pad=0&current_region=ID&app_type=normal&sys_region=US&last_install_time=1794439807&timezone_name=GMT&residence=ID&app_language=en&timezone_offset=0&host_abi=arm64-v8a&locale=en&ac2=wifi5g&uoo=0&op_region=ID&build_number=48.0.2&region=US&ts=1796008662&iid=7713795597757204242&device_id=7707058164441630216`
- **Request body**:

```
{"voucher_type_ids":"7713486999704848129,7713486999705093889,7713224071254001409,7713224071253739265,7713486999705011969,7713486999705028353,7713224071253935873,7713765739290724102,7713224071253952257,7713486999704995585,7713121241800394497,7713121241800296193,7713224071253870337,7713486999704930049,7713486999704946433,7713224071253886721,7713121241800378113,7713121241800279809","traffic_source":6,"request_source":13,"bcm_coupon_id":"d094067d46718c1909620a3682a0f9ec,a0e38457d09ccc7015750cac390b59d6,0705ae90ec68a3db67c3edd12a90b945,45b5cf0016ff87162f72e10f45546ba1,282deed7b9afa14dceb6401db241f141,ed6b368f2ea622fed7d25c86195ab349,fad14088f7d2a63ff0aa578ed3fd597f,c1e3d55e0d5594aa12c2849de60896d4,3afc5f0b1b0e36480524c396b8ac4327,5e864ab2aae00526c6f6862d15060bca,985c7693d171e8ae3d6567db46f8c3c4
```

- **Response body**:

```
{"code":0,"message":"","data":{"succeed_vouchers":{"7713224071253886721":{"voucher_id":"7713798379416176392","voucher_type_id":"7713224071253886721","status":1,"cost_type":1,"cost_role":3,"reduction_type":2,"claim_user_type":1,"use_limit_type":2,"claim_time":1796008663,"usable_start_time":1796007600,"usable_end_time":1796083200,"main_order_id":"","face_value":"17","voucher_business_type":"1","cost_role_id":"1525653","vap_schema_type":1,"background":{"height":800,"width":800,"uri":"tos-alisg-i-aphluv4xwc-sg/5a2a729e32636788ea4ed9cc5a314e01.png","url_list":["https://p16-oec-sg.ibyteimg.com/tos-alisg-i-aphluv4xwc-sg/5a2a729e32636788ea4ed9cc5a314e01.png~tplv-aphluv4xwc-resize-png:800:800.png?dr=15580&t=555f072d&ps=933b5bde&shp=33586efc&shcp=9b759fb9&idc=my&from=861433596","https://p19-oec-sg.ibyteimg.com/tos-alisg-i-aphluv4xwc-sg/5a2a729e32636788ea4ed9cc5a314e01.png~tplv-aphluv4xwc-resize-png:800:800.png?dr=15580&t=555f072d&ps=933b5bde&shp=33586efc&shcp=9b759fb9&idc=my&from=861433596"]},"selected":false,"promotion_id":"","is_best":false,"selectable":true,"has_multi_count":false,"status_text":"Claimed","cost_role_text":"TikTok Shop coupons","discount_text":"17% off","threshold_text":"on
```
