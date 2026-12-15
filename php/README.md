# Crawlora PlayStation API client for PHP (`crawlora/playstation`)

This PHP package calls Crawlora's hosted PlayStation API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering PlayStation Store search, categories, latest releases, deals, products, and concept reviews. It does not call or scrape PlayStation directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-php-pricing)

## Install

```sh
composer require crawlora/playstation
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Playstation\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("playstation-search", ['term' => 'Gran Turismo', 'cc' => 'US', 'l' => 'en']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 10 API operations.

## Supported PlayStation API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-playstation/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-playstation). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-playstation/blob/main/docs/usage.md).
