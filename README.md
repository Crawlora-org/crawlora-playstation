# PlayStation clients for Crawlora

Official Crawlora client packages for the hosted PlayStation API. Access 10 API endpoints covering PlayStation Store search, categories, latest releases, deals, products, and concept reviews from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape PlayStation locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by PlayStation or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/playstation`](javascript/README.md)
- Python: [`crawlora-playstation`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-playstation`](go.mod)
- Ruby: [`crawlora-playstation`](ruby/README.md)
- Java: [`net.crawlora:crawlora-playstation:0.1.0`](java/README.md)
- PHP: [`crawlora/playstation`](php/README.md)
- Rust: [`crawlora-playstation`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 10 selected public PlayStation API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/playstation/browse` | `playstation-browse` | Browse the PlayStation Store all-games grid |
| `GET` | `/playstation/category` | `playstation-category` | Browse a PlayStation Store category grid |
| `GET` | `/playstation/concept` | `playstation-concept` | Get PlayStation Store details for a concept (game hub) |
| `GET` | `/playstation/concept/reviews` | `playstation-concept-reviews` | Get PlayStation concept reviews |
| `GET` | `/playstation/deals` | `playstation-deals` | Get PlayStation Store deals shelves |
| `GET` | `/playstation/latest` | `playstation-latest` | Get PlayStation Store latest-release shelves |
| `GET` | `/playstation/page` | `playstation-page` | Get a PlayStation Store merchandising page by alias |
| `GET` | `/playstation/product` | `playstation-product` | Get PlayStation Store details for a single product |
| `GET` | `/playstation/search` | `playstation-search` | Search the PlayStation Store |
| `GET` | `/playstation/suggest` | `playstation-suggest` | Get PlayStation Store search suggestions for a term |

## License

MIT. See [LICENSE](LICENSE).
