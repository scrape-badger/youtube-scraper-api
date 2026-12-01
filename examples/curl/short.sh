#!/usr/bin/env bash
# Get a Short with the ScrapeBadger YouTube Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/short.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/short

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/youtube/shorts/Ti7BtGlBcso" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY"
