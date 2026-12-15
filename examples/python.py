import os

from crawlora_playstation import PlayStationClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PlayStationClient(api_key=api_key) as client:
    search = client.search(term='Gran Turismo', cc='US', l='en')
    print('search', search)
    deals = client.deals(cc='US', l='en')
    print('deals', deals)
