# POST `/api/v1/shop/cart/get_entry`

**Status**: `200`

## Request

```
https://oec22-normal-alisg.tokopediax.com/api/v1/shop/cart/get_entry?request_tag_from=lynx&device_platform=android&os=android&ssmix=a&_rticket=1796009019662&channel=googleplay&aid=1233&app_name=musical_ly&version_code=480002&version_name=48.0.2&manifest_version_code=2024800020&update_version_code=2024800020&ab_version=48.0.2&resolution=1080*2122&dpi=460&device_type=Redmi%20Note%207&device_brand=Xiaomi&language=en&os_api=29&os_version=10&ac=wifi&is_pad=0&current_region=ID&app_type=normal&sys_region=US&last_install_time=1794439807&timezone_name=GMT&residence=ID&app_language=en&timezone_offset=0&host_abi=arm64-v8a&locale=en&ac2=wifi5g&uoo=0&op_region=ID&build_number=48.0.2&region=US&ts=1796009018&iid=7713795597757204242&device_id=7707058164441630216
```

Header penting:

```
x-argus: ...
x-gorgon: 8404...
x-khronos: 1796009019
x-ladon: ...
x-ss-stub: ...
x-tt-token: ...
user-agent: com.zhiliaoapp.musically/2024800020 (Linux; U; Android 10; en; Redmi Note 7; ...)
```

Body:

```
{"cart_entry_from":22}
```

## Response

```
{"code":0,"data":{"link":"aweme://roma_redirect/?spark_page=cart","item_count":1},"message":"success"}
```