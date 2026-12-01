#!/usr/bin/env bash
# Get video details with the ScrapeBadger YouTube Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/video.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/get-video

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/youtube/videos/dQw4w9WgXcQ" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY"
