# Crawlora PlayStation Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| playstation | `playstation.browse` | `playstation-browse` | `GET /playstation/browse` | `page` (query i64)<br>`cc` (query String)<br>`l` (query String)<br>`filter` (query Vec<String>)<br>`sort` (query String enum{release_date_desc, release_date_asc, price_asc, price_desc, name_asc, name_desc}) | `ApiKeyAuth` | `PlaystationBrowseResponse` |  |
| playstation | `playstation.category` | `playstation-category` | `GET /playstation/category` | `id` (query String required)<br>`page` (query i64)<br>`cc` (query String)<br>`l` (query String)<br>`filter` (query Vec<String>)<br>`sort` (query String enum{release_date_desc, release_date_asc, price_asc, price_desc, name_asc, name_desc}) | `ApiKeyAuth` | `PlaystationCategoryResponse` |  |
| playstation | `playstation.concept` | `playstation-concept` | `GET /playstation/concept` | `id` (query String required)<br>`cc` (query String)<br>`l` (query String) | `ApiKeyAuth` | `PlaystationConceptResponse` |  |
| playstation | `playstation.concept_reviews` | `playstation-concept-reviews` | `GET /playstation/concept/reviews` | `id` (query String required)<br>`cc` (query String)<br>`l` (query String)<br>`page` (query i64)<br>`page_size` (query i64)<br>`sort` (query String enum{latest, oldest, helpful})<br>`rating` (query i64) | `ApiKeyAuth` | `PlaystationConceptReviewsResponse` |  |
| playstation | `playstation.deals` | `playstation-deals` | `GET /playstation/deals` | `cc` (query String)<br>`l` (query String) | `ApiKeyAuth` | `PlaystationDealsResponse` |  |
| playstation | `playstation.latest` | `playstation-latest` | `GET /playstation/latest` | `cc` (query String)<br>`l` (query String) | `ApiKeyAuth` | `PlaystationLatestResponse` |  |
| playstation | `playstation.page` | `playstation-page` | `GET /playstation/page` | `alias` (query String required)<br>`cc` (query String)<br>`l` (query String) | `ApiKeyAuth` | `PlaystationPageResponse` |  |
| playstation | `playstation.product` | `playstation-product` | `GET /playstation/product` | `id` (query String required)<br>`cc` (query String)<br>`l` (query String) | `ApiKeyAuth` | `PlaystationProductResponse` |  |
| playstation | `playstation.search` | `playstation-search` | `GET /playstation/search` | `term` (query String required)<br>`page` (query i64)<br>`page_size` (query i64)<br>`cc` (query String)<br>`l` (query String) | `ApiKeyAuth` | `PlaystationSearchResponse` |  |
| playstation | `playstation.suggest` | `playstation-suggest` | `GET /playstation/suggest` | `term` (query String required)<br>`limit` (query i64)<br>`cc` (query String)<br>`l` (query String) | `ApiKeyAuth` | `PlaystationSuggestResponse` |  |
