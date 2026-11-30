# POST `https://oec22-normal-alisg.tokopediax.com/api/v1/mall/homepage/refresh_bff`

**Status**: `200`

## Request

```
https://oec22-normal-alisg.tokopediax.com/api/v1/mall/homepage/refresh_bff?request_tag_from=lynx&device_platform=android&os=android&ssmix=a&_rticket=1796008951772&channel=googleplay&aid=1233&app_name=musical_ly&version_code=480002&version_name=48.0.2&manifest_version_code=2024800020&update_version_code=2024800020&ab_version=48.0.2&resolution=1080*2122&dpi=460&device_type=Redmi%20Note%207&device_brand=Xiaomi&language=en&os_api=29&os_version=10&ac=wifi&is_pad=0&current_region=ID&app_type=normal&sys_region=US&last_install_time=1794439807&timezone_name=GMT&residence=ID&app_language=en&timezone_offset=0&host_abi=arm64-v8a&locale=en&ac2=wifi5g&uoo=0&op_region=ID&build_number=48.0.2&region=US&ts=1796008950&iid=7713795597757204242&device_id=7707058164441630216&tt_ug_shoptab_new=0
```

Header penting:

```
x-bd-kmsv: 0
x-ss-req-ticket: 1796008951777
x-tt-pba-encode: 4020
x-tt-referer: https://lf16-gecko-source.tiktokcdn.com/obj/byte-gurd-source-sg/tiktok/fe/live/tiktok_ecom_hybrid_mall/global_search/global_search/template.sea.js
x-tt-token: 036bd6d9c85a6d6bb5bb36457cfba1e692010c9fa91aca2fb6abf27257c423650621a846a74aac2f756f7aafc7b65126ada0acc2088fa24266056cce150f2755fbc896015e5c7f382f76b08647b8006bcc6d64b6d9a9a27758027685bfeec5deb056d--0a4e0a202955f1835343b524c34d32160142c725fe9e0689d7a5cca0dccfd2ea735a78d71220a4b37e9064366e60581f781dcdbf9f19e2efa079e0c38f2f7232e8b64853f1eb1801220674696b746f6b-3.0.1
x-vc-bdturing-sdk-version: 2.4.4.i18n
x-tt-request-tag: n=0;nr=111;bg=0;s=-1;p=0
content-type: application/json
x-ss-stub: 0B6E2EFC00F74918ACB490F91B98ADE0
x-tt-store-region: id
x-tt-store-region-src: uid
x-ss-dp: 1233
x-tt-trace-id: 00-2a79c199106af4f8911ad146087404d1-2a79c199106af4f8-01
user-agent: com.zhiliaoapp.musically/2024800020 (Linux; U; Android 10; en; Redmi Note 7; Build/QKQ1.190910.002; Cronet/TTNetVersion:61c46069 2026-11-11 QuicVersion:11b0c8c6 2026-10-27)
x-argus: 7L81stfho7jO1oSqblgizvLurnuqWP1nFWAQ3KU8Z8xewqbm9/bGNNZ65FOoqvg7gBV/wAEO/iDOzHY6+SwUWHrarLcs9HdmkStaRF7XUgnDJbc1r/OQznDkJlOs6T+zQqWJuEVCTG7Xvt502T9U5s3WFFuCHZ0OzFCKT87fjKkj7nq320qANLDaKZfu+HOJnu7QEq4OicTv/YT8Rcrnp3GaIByujdDM0r8KHPdWb+YYM6c7sLezpFC/BkrqD4DmbTEGk0TEFlIMbrLUPve8QyLh87xclXaWAC7ylAMSj4wAhZa2BDdMrFJb0gsK13xdwkrz/kTMrocPZNFE8k8YBIHjv+SG7tdp1/XEgC1j6imfKW8GACa4aECDBBMn76YuH46BhmaZA/5WbR/kIEEG8xSN/LtCrteKV0Xc3SsyEg0llb72c7MZ89ggaLMn5JieW8exrdYJi4wR1vpjjaaLaeodC70i4iSNs5Y3RxpJZHFZjD+/2MU1JGL+0o47i8MjPR7BPZmuzFt2Kuocow2NCpjHUQAStaqL6eAwagNqxMnHLFhs8Xfk+AvOUkBXM/iERmPvYFHL/wq4YNHpsoDImqPC+X4CxErXIJRWNVq+xRon0C5inEV5Q1RZW1Jd3D3iE1h0rxZRPsHx9PirZg4VOPV0wHN8f1xiB/C4cbkD0wSkYFn5MgePY+6DTHLHSGEZl2cEGd7VU1OkfN5Itq0KiXEkCfHYKEQICYbjZZCZQolVV/gOYmsKPp+GggAm8GPsoki05XJmIkevyO+HY3OV4tAa
x-gorgon: 8404a06110001de66f61a0a3e4265899cc9da051cc87b5cdfe5a
x-khronos: 1796008952
x-ladon: DkL4Fb29VkHmheAUzNM0wkIQLclAliZSwfkim80KVCwwzxh/
x-tts-csid: yNkBAwIACQUACRRDYKAAAAD+AAABV7qmGbvPxqBoBuUQa93nFiyUR45kUIL95ykiuUGPebdwc/icfvSELTDMzIyeKP2l02VGvO2ggzhEA3GFZ/crIj4rQ2K4skaj1MglpjhGENCKfuwey7uFQNgjd2BAq32d/q9JH46Ld6DZ+qbfaa//QhwKPdlw3CfaiaXMKcmssJLNUbwGrM+Vzp3BAX2CT7D2nKGE1vK2pQBdrh5uKD4fYuiE+Aqu1dYxvlhZLu/1+nh8r7ZN80nyQ0YuHr8jSZShD0iWHZWzCsHaNDS8pvf5YTQlqTOK1yYLPW+gMWYJ3uTNPmW7qKDmS60vR6a4qvFD6qlfCTI7I3xxhNJ83FEIR3OWAKsb2IYGfyQv1yzbg60FpIVi7W9eGF6+qjF0KyMB2ljZZLUrsScwTZqzX+uTNRvbp58ARGNozB8azswNinGfEVZeE3C1My/FMGnY+wAZ2OWHXHYGtGe1SYha
```

Body:

```
{"page_id":"7291651774371610881","mall_extra_info":"{\"mall_homepage_visited_type\":\"1\",\"mall_out_source\":\"homepage_bottom_2tab.in_app\"}","common_params":{"is_tool_panel_fold":"true"},"shop_tab_params":{"index":2,"position":2},"gecko_params":{"fe_code_version":37},"refresh_component_keys":["new_user_search","new_user_tool_panel"],"scene":"tool_panel_refresh"}
```

## Response

```
{"code":0,"data":{"style":{"status_bar_style":0,"bg_color":{"color":"#FFFFFF","color_dark":"#000000"}},"header":{"id":"header_section","style":{},"items":[{"type":"header","id":"header","only_one":1,"load_required":1,"style":{"height_info":{"estimated":44}},"data":{"ab_params":{"ec_photo_search_area_size":0,"ec_photo_search_entrance_style":1,"mall_search_autoplay_interval":5000,"tt_mall_page_theme":0,"ttmall_search_margin":0,"ttmall_search_opt_parse":0},"component_list":[{"key":"new_user_search","data":[{"type":4,"btm_data":{"btm_c":"c8603","material_traffic_log":{"placement_key":"tool_new"}}},{"type":6,"style":"{\"button_name\":\"cart\",\"link\":{\"link\":\"aweme://roma_redirect/?spark_page=cart\"}}","tip_list":[{"type":1,"data":"1","source":3,"priority":5},{"type":2,"data":"{\"cart_benefit_transparent\":\"{\\\"biz_type\\\":9,\\\"cart_item_id\\\":0,\\\"voucher_type_id\\\":77087202865200
```
