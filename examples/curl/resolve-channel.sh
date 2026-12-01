#!/usr/bin/env bash
# Resolve a handle to a channel ID with the ScrapeBadger YouTube Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/resolve-channel.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/resolve-channel

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/youtube/channels/resolve" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'handle=@YouTube'
