#!/usr/bin/env bash
# Get trending videos with the ScrapeBadger YouTube Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/trending.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/trending

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/youtube/trending" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'gl=US'
