"""
olx-listings — Python example.

    pip install apify-client
    export APIFY_TOKEN=...        # https://console.apify.com/account/integrations
    python run.py

Docs: https://apify.com/bovi/olx-listings
"""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {   'searchQuery': 'nike',
    'domain': 'olx.pl',
    'maxItems': 100,
    'minPrice': 0,
    'maxPrice': 0,
    'proxyConfiguration': {}}

run = client.actor("bovi/olx-listings").call(run_input=run_input)

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
