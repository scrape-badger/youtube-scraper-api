#!/usr/bin/env bash
# Get channel details with the ScrapeBadger YouTube Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/channel.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/channel

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/youtube/channels/UCBR8-60-B28hp2BmDPdntcQ" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY"
