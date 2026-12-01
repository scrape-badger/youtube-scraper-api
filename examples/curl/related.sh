#!/usr/bin/env bash
# Get related videos with the ScrapeBadger YouTube Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/related.sh

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/youtube/videos/dQw4w9WgXcQ/related" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY"
