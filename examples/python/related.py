"""Get related videos with the ScrapeBadger YouTube Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/related.py
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

video_id = "dQw4w9WgXcQ"

response = requests.get(
    f"https://scrapebadger.com/v1/youtube/videos/{video_id}/related",
    headers={"X-API-Key": API_KEY},
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
