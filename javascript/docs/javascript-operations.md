# Crawlora PlayStation JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| playstation | `playstation.browse` | `playstation-browse` | `GET /playstation/browse` | `page` (query number)<br>`cc` (query string)<br>`l` (query string)<br>`filter` (query Array<string>)<br>`sort` (query "release_date_desc" \| "release_date_asc" \| "price_asc" \| "price_desc" \| "name_asc" \| "name_desc") | `ApiKeyAuth` | `PlaystationBrowseResponse` |  |
| playstation | `playstation.category` | `playstation-category` | `GET /playstation/category` | `id` (query string required)<br>`page` (query number)<br>`cc` (query string)<br>`l` (query string)<br>`filter` (query Array<string>)<br>`sort` (query "release_date_desc" \| "release_date_asc" \| "price_asc" \| "price_desc" \| "name_asc" \| "name_desc") | `ApiKeyAuth` | `PlaystationCategoryResponse` |  |
| playstation | `playstation.concept` | `playstation-concept` | `GET /playstation/concept` | `id` (query string required)<br>`cc` (query string)<br>`l` (query string) | `ApiKeyAuth` | `PlaystationConceptResponse` |  |
| playstation | `playstation.conceptReviews` | `playstation-concept-reviews` | `GET /playstation/concept/reviews` | `id` (query string required)<br>`cc` (query string)<br>`l` (query string)<br>`page` (query number)<br>`page_size` (query number)<br>`sort` (query "latest" \| "oldest" \| "helpful")<br>`rating` (query number) | `ApiKeyAuth` | `PlaystationConceptReviewsResponse` |  |
| playstation | `playstation.deals` | `playstation-deals` | `GET /playstation/deals` | `cc` (query string)<br>`l` (query string) | `ApiKeyAuth` | `PlaystationDealsResponse` |  |
| playstation | `playstation.latest` | `playstation-latest` | `GET /playstation/latest` | `cc` (query string)<br>`l` (query string) | `ApiKeyAuth` | `PlaystationLatestResponse` |  |
| playstation | `playstation.page` | `playstation-page` | `GET /playstation/page` | `alias` (query string required)<br>`cc` (query string)<br>`l` (query string) | `ApiKeyAuth` | `PlaystationPageResponse` |  |
| playstation | `playstation.product` | `playstation-product` | `GET /playstation/product` | `id` (query string required)<br>`cc` (query string)<br>`l` (query string) | `ApiKeyAuth` | `PlaystationProductResponse` |  |
| playstation | `playstation.search` | `playstation-search` | `GET /playstation/search` | `term` (query string required)<br>`page` (query number)<br>`page_size` (query number)<br>`cc` (query string)<br>`l` (query string) | `ApiKeyAuth` | `PlaystationSearchResponse` |  |
| playstation | `playstation.suggest` | `playstation-suggest` | `GET /playstation/suggest` | `term` (query string required)<br>`limit` (query number)<br>`cc` (query string)<br>`l` (query string) | `ApiKeyAuth` | `PlaystationSuggestResponse` |  |
