# Traffic Contoh — TikTok 48.0.2

Semua request di folder ini diambil dari capture asli `com.zhiliaoapp.musically`
48.0.2 region ID (Alisg/Singapore), 2026-11-30. Semua `status 200` `code:0`.

| File | Endpoint | Method | Fungsi |
|---|---|---|---|
| `api_v2_mall_shop_tab_reach_get.md` | `/api/v2/mall/shop_tab/reach/get` | POST | reach shop tab |
| `api_v1_mall_voucher_panel_get.md` | `/api/v1/mall/voucher_panel/get` | POST | panel voucher mall |
| `api_v1_promotion_voucher_list.md` | `/api/v1/promotion/voucher/list` | GET | daftar voucher |
| `api_v1_promotion_voucher_claim.md` | `/api/v1/promotion/voucher/claim` | POST | klaim voucher |
| `api_v1_shop_cart_get_entry.md` | `/api/v1/shop/cart/get_entry` | POST | entry cart |
| `api_v1_shop_cart_get_cart.md` | `/api/v1/shop/cart/get_cart` | POST | isi cart (TTEncrypt) |
| `api_v1_mall_homepage_refresh_bff.md` | `/api/v1/mall/homepage/refresh_bff` | POST | homepage mall |
| `api_v1_promotion_caravel_get_page.md` | `/api/v1/promotion/caravel/get_page` | POST | halaman promo |
| `api_v1_shop_bill_info_render.md` | `/api/v1/shop/bill_info/render` | POST | render bill |
| `api_v2_shop_bill_info_get.md` | `/api/v2/shop/bill_info/get` | POST | detail bill (TTEncrypt) |
| `aweme_v2_feed.md` | `/aweme/v2/feed/` | POST | feed video (protobuf) |

Tiap file: URL, status, request body, response body.

Header wajib: `x-argus`, `x-gorgon`, `x-ladon`, `x-khronos`, `x-ss-stub`,
`x-ss-req-ticket`, `x-tt-token` (login), `x-common-params-v2`, `user-agent`, `cookie`.

Catatan: body shop/feed pakai TTEncrypt (gzip+AES) dari `libEncryptor.so`,
bukan JSON plaintext. Tanpa `x-tt-token`, endpoint shop balas 200 tapi data kosong.