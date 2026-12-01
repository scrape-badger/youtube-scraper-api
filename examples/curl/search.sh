#!/usr/bin/env bash
# Search YouTube with the ScrapeBadger YouTube Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/search.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/search

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/youtube/search" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'query=lofi hip hop'
