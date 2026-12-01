#!/usr/bin/env bash
# Get a channel's videos with the ScrapeBadger YouTube Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/channel-videos.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/channel-videos

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/youtube/channels/UCBR8-60-B28hp2BmDPdntcQ/videos" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY"
