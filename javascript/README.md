# @crawlora-org/playstation — PlayStation API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted PlayStation API.
It exposes 10 API endpoints for PlayStation Store search, categories, latest releases, deals, products, and concept reviews through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-javascript-homepage). It does not run a browser or scrape PlayStation locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by PlayStation or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-javascript-pricing)

## Install

```sh
npm install @crawlora-org/playstation
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { PlayStationClient } from "@crawlora-org/playstation";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PlayStationClient({ apiKey });
const result1 = await client.search({ term: "Gran Turismo", cc: "US", l: "en" });
console.log(result1);
const result2 = await client.deals({ cc: "US", l: "en" });
console.log(result2);
```

The client also exports `Client` as an alias for `PlayStationClient`. Operation
methods are available directly in camelCase and through the `playstation`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-playstation/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-playstation/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported PlayStation API endpoints

This package exposes each route below as a direct method and through the `playstation` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-playstation/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
