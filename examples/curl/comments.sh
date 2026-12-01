#!/usr/bin/env bash
# Get video comments with the ScrapeBadger YouTube Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/comments.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/video-comments

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/youtube/videos/dQw4w9WgXcQ/comments" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY"
