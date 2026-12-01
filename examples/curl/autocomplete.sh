#!/usr/bin/env bash
# Get search suggestions with the ScrapeBadger YouTube Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/autocomplete.sh

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/youtube/autocomplete" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'query=lofi'
