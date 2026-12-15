# PlayStation API endpoint reference and client usage

This reference lists all 10 public PlayStation API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/playstation`, `crawlora-playstation`, and `crawlora-playstation` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape PlayStation locally; Crawlora is independent from and not endorsed by PlayStation or its owners.

The package tracks the public API contract revision `sha256:6f6b5cae509705bf0ab6d6f494682f4372cb003cb20cfc91fb23ce42d7dda04c` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `playstation`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `browse` | `browse` | `playstation.browse` | `GET /playstation/browse` | `page` (query, optional), `cc` (query, optional), `l` (query, optional), `filter` (query, optional), `sort` (query, optional; values: `release_date_desc`, `release_date_asc`, `price_asc`, `price_desc`, `name_asc`, `name_desc`) | Browse the PlayStation Store all-games grid |
| `category` | `category` | `playstation.category` | `GET /playstation/category` | `id` (query, required), `page` (query, optional), `cc` (query, optional), `l` (query, optional), `filter` (query, optional), `sort` (query, optional; values: `release_date_desc`, `release_date_asc`, `price_asc`, `price_desc`, `name_asc`, `name_desc`) | Browse a PlayStation Store category grid |
| `concept` | `concept` | `playstation.concept` | `GET /playstation/concept` | `id` (query, required), `cc` (query, optional), `l` (query, optional) | Get PlayStation Store details for a concept (game hub) |
| `conceptReviews` | `concept_reviews` | `playstation.concept_reviews` | `GET /playstation/concept/reviews` | `id` (query, required), `cc` (query, optional), `l` (query, optional), `page` (query, optional), `page_size` (query, optional), `sort` (query, optional; values: `latest`, `oldest`, `helpful`), `rating` (query, optional) | Get PlayStation concept reviews |
| `deals` | `deals` | `playstation.deals` | `GET /playstation/deals` | `cc` (query, optional), `l` (query, optional) | Get PlayStation Store deals shelves |
| `latest` | `latest` | `playstation.latest` | `GET /playstation/latest` | `cc` (query, optional), `l` (query, optional) | Get PlayStation Store latest-release shelves |
| `page` | `page` | `playstation.page` | `GET /playstation/page` | `alias` (query, required), `cc` (query, optional), `l` (query, optional) | Get a PlayStation Store merchandising page by alias |
| `product` | `product` | `playstation.product` | `GET /playstation/product` | `id` (query, required), `cc` (query, optional), `l` (query, optional) | Get PlayStation Store details for a single product |
| `search` | `search` | `playstation.search` | `GET /playstation/search` | `term` (query, required), `page` (query, optional), `page_size` (query, optional), `cc` (query, optional), `l` (query, optional) | Search the PlayStation Store |
| `suggest` | `suggest` | `playstation.suggest` | `GET /playstation/suggest` | `term` (query, required), `limit` (query, optional), `cc` (query, optional), `l` (query, optional) | Get PlayStation Store search suggestions for a term |

## Client forms

- JavaScript: import `PlayStationClient` (also exported as `Client`) from `@crawlora-org/playstation`; use `new PlayStationClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `PlayStationClient` (also exported as `Client`) from `crawlora_playstation`; use `with PlayStationClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncPlayStationClient`, used with `async with` and `await`.
- Rust: add `crawlora-playstation` with Cargo; import `Client` and the generated operation parameter struct, then call `client.playstation.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-playstation/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
