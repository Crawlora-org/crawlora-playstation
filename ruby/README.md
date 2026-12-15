# Crawlora PlayStation API client for Ruby (`crawlora-playstation`)

This Ruby gem calls Crawlora's hosted PlayStation API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering PlayStation Store search, categories, latest releases, deals, products, and concept reviews; it does not call or scrape PlayStation directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-ruby-pricing)

## Install

```ruby
gem "crawlora-playstation"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/playstation"

client = Crawlora::Playstation::Client.new
result = client.request("playstation-search", JSON.parse("{\"term\": \"Gran Turismo\", \"cc\": \"US\", \"l\": \"en\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 10 API operations.

```ruby
client = Crawlora::Playstation::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported PlayStation API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-playstation/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-playstation) for account setup, the API operation reference, and release history.
