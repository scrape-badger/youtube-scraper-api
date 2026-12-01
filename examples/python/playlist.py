"""Get a playlist with the ScrapeBadger YouTube Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/playlist.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/playlist
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

playlist_id = "UUBR8-60-B28hp2BmDPdntcQ"

response = requests.get(
    f"https://scrapebadger.com/v1/youtube/playlists/{playlist_id}",
    headers={"X-API-Key": API_KEY},
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
