"""Resolve a handle to a channel ID with the ScrapeBadger YouTube Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/resolve-channel.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/resolve-channel
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/youtube/channels/resolve",
    headers={"X-API-Key": API_KEY},
    params={
        "handle": "@YouTube",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
