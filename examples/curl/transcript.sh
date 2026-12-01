#!/usr/bin/env bash
# Get a video transcript with the ScrapeBadger YouTube Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/transcript.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/video-transcript

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/youtube/videos/dQw4w9WgXcQ/transcript" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY"
