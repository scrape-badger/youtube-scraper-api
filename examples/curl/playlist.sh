#!/usr/bin/env bash
# Get a playlist with the ScrapeBadger YouTube Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/playlist.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/playlist

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/youtube/playlists/UUBR8-60-B28hp2BmDPdntcQ" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY"
