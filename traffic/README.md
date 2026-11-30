# Traffic Contoh — TikTok 48.0.2 (semua status 200)

Semua request di folder ini diambil dari capture asli `com.zhiliaoapp.musically`
48.0.2 di region ID (Alisg/Singapore), 2026-11-30. Setiap file adalah satu entry
HAR lengkap: `request` (method, url, headers, postData) + `response` (status, body).

## Isi

| File | Endpoint | Method | Body request | Response singkat |
|---|---|---|---|---|
| `api_v2_mall_shop_tab_reach_get.json` | `/api/v2/mall/shop_tab/reach/get` | POST | `{"mall_version":"v3","reach_scene":2}` | `{"code":0,"data":{},"message":"success"}` |
| `api_v1_mall_voucher_panel_get.json` | `/api/v1/mall/voucher_panel/get` | POST | (kosong) | `{"code":0,...,"data":{"vouchers":[...]}}` panel voucher mall |
| `api_v1_promotion_voucher_list.json` | `/api/v1/promotion/voucher/list` | GET | — | `{"code":0,...,"data":{"vouchers":[...]}}` daftar voucher (status=3) |
| `api_v1_promotion_voucher_claim.json` | `/api/v1/promotion/voucher/claim` | POST | `{"voucher_type_ids":"..."}` | `{"code":0,...,"data":{"succeed_vouchers":{...}}}` klaim voucher |
| `api_v1_shop_cart_get_entry.json` | `/api/v1/shop/cart/get_entry` | POST | `{"cart_entry_from":22}` | `{"code":0,...,"data":{"link":"aweme://...","item_count":1}}` |
| `api_v1_shop_cart_get_cart.json` | `/api/v1/shop/cart/get_cart` | POST | (terenkripsi TTEncrypt) | `{"code":0,...,"data":{"shop_cards":[...]}}` isi cart |
| `api_v1_mall_homepage_refresh_bff.json` | `/api/v1/mall/homepage/refresh_bff` | POST | `{"page_id":"...","mall_extra_info":"..."}` | `{"code":0,...,"data":{"style":...,"header":...}}` homepage mall |
| `api_v1_promotion_caravel_get_page.json` | `/api/v1/promotion/caravel/get_page` | POST | `{"request_config":{...},"construction...}` | `{"code":0,...,"data":{"page_info":{...},"component_data_list":[...]}}` halaman promo |
| `api_v1_shop_bill_info_render.json` | `/api/v1/shop/bill_info/render` | POST | `{"bill_info_server_params":"..."}` | `{"code":0,"message":"Ignorable payment error"}` (render bill, error dianggap normal) |
| `api_v2_shop_bill_info_get.json` | `/api/v2/shop/bill_info/get` | POST | (gzip TTEncrypt) | (protobuf TTEncrypt) detail bill |
| `aweme_v2_feed.json` | `/aweme/v2/feed/` (api22-core) | POST | (gzip TTEncrypt) | `application/x-protobuf` feed video |

## Header yang dipakai (semua endpoint di atas)

```
x-argus, x-gorgon, x-ladon, x-khronos, x-ss-stub, x-ss-req-ticket,
x-tt-token, x-tt-store-region, x-tt-store-region-src, x-tt-request-tag,
x-tt-trace-id, x-bd-kmsv, x-tt-pba-encode, x-vc-bdturing-sdk-version,
x-ttnet-race-backup-host, x-common-params-v2, user-agent, cookie
```

`x-gorgon` di feed: `8404e0c81000...` — prefix `8404e0c8` (build 48.0.2, varian
core/alisg). `x-khronos` = detik saat request. `x-ss-stub` = MD5(body) uppercase.

## Catatan

- Body request shop (`get_cart`, `bill_info`) dan feed menggunakan **TTEncrypt**
  (gzip + AES) dari `libEncryptor.so` — bukan plaintext JSON.
- `x-tt-token` adalah session token login; tanpa itu endpoint shop balas 200 tapi
  data kosong / `not login`.
- Semua contoh sudah `status 200` `code:0` dari server asli — bukan mockup.