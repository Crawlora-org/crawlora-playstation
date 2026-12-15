# crawlora-playstation — PlayStation API client for Python

Python client for Crawlora's hosted PlayStation API. It exposes 10 API endpoints covering PlayStation Store search, categories, latest releases, deals, products, and concept reviews. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-python-homepage); the package does not run a browser or scrape
PlayStation locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
PlayStation or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-python-pricing)

## Install

```sh
python -m pip install crawlora-playstation
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_playstation import PlayStationClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PlayStationClient(api_key=api_key) as client:
    result_1 = client.search(term='Gran Turismo', cc='US', l='en')
    print(result_1)
    result_2 = client.deals(cc='US', l='en')
    print(result_2)
```

The package also exports `Client` as an alias for `PlayStationClient`. Operation
methods are available directly in snake_case and through the `playstation`
group. The async package client is `AsyncPlayStationClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-playstation/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-playstation/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_playstation import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(term='Gran Turismo', cc='US', l='en')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-playstation/blob/main/examples/python.py) for a complete usage example.

## Supported PlayStation API endpoints

This package exposes every route below through direct snake_case methods and the `playstation` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-playstation/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
