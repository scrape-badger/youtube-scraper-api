#!/usr/bin/env python3
"""Free YouTube scraper: YouTube search results or a channel's videos to CSV or JSON.

    pip install -r requirements.txt
    export SCRAPEBADGER_API_KEY="your_api_key"   # 1,000 free credits: https://scrapebadger.com/auth/signup?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=youtube-scraper-api
    python scrape.py "python tutorial" --pages 2 --out videos.csv
    python scrape.py --channel @mkbhd --pages 3 --out mkbhd.csv

One row per video: video id, title, channel, views, published, duration and link.
Runs on the ScrapeBadger YouTube Scraper API (https://scrapebadger.com/youtube-scraper?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=youtube-scraper-api), one request per page.
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import json
import os
import sys
from pathlib import Path
from typing import Any

from scrapebadger import (
    AuthenticationError,
    InsufficientCreditsError,
    ScrapeBadger,
    ScrapeBadgerError,
)

COLUMNS = [
    "position",
    "video_id",
    "title",
    "channel",
    "views",
    "views_text",
    "published",
    "duration",
    "is_short",
    "is_live",
    "url",
]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="YouTube search results or a channel's videos to CSV or JSON.",
        epilog='Examples: python scrape.py "python tutorial" --out videos.csv | '
        "python scrape.py --channel @mkbhd --out mkbhd.csv",
    )
    p.add_argument("query", nargs="?", help='what to search for, e.g. "python tutorial"')
    p.add_argument(
        "--channel", help="list a channel's videos instead: @handle, channel URL or UC... id"
    )
    p.add_argument("--pages", type=int, default=1, help="pages to fetch (default 1)")
    p.add_argument(
        "--sort-by",
        choices=["relevance", "views"],
        help="search order: relevance (default) or views (most viewed); use --upload-date for recent videos",
    )
    p.add_argument(
        "--upload-date",
        choices=["hour", "today", "week", "month", "year"],
        help="only videos uploaded in this period (search only)",
    )
    p.add_argument(
        "--duration",
        choices=["short", "medium", "long"],
        help="short (under 4 min), medium (4-20 min) or long (over 20 min); search only",
    )
    p.add_argument("--gl", help="content region, e.g. US, GB, DE")
    p.add_argument("--out", default="videos.csv", help="output file, .csv or .json")
    args = p.parse_args()
    if bool(args.query) == bool(args.channel):
        p.error("give a search query or --channel, not both")
    return args


def row(position: int, item: dict[str, Any], channel: str | None) -> dict[str, Any]:
    video_id = item.get("video_id")
    return {
        "position": position,
        "video_id": video_id,
        "title": item.get("title"),
        "channel": channel or item.get("channel_name"),
        "views": item.get("view_count"),
        "views_text": item.get("view_count_text"),
        "published": item.get("published_at") or item.get("published_time_text"),
        "duration": item.get("duration"),
        "is_short": item.get("is_short"),
        "is_live": item.get("is_live"),
        "url": f"https://www.youtube.com/watch?v={video_id}" if video_id else item.get("url"),
    }


async def channel_id_of(client: ScrapeBadger, channel: str) -> str:
    if channel.startswith("UC") and len(channel) == 24:
        return channel
    if channel.startswith("http"):
        resolved = await client.youtube.channels.resolve(url=channel)
    else:
        resolved = await client.youtube.channels.resolve(handle=channel)
    channel_id = resolved.model_dump(mode="json").get("channel_id")
    if not channel_id:
        raise SystemExit(f"Could not find the YouTube channel {channel!r}.")
    return channel_id


async def scrape(args: argparse.Namespace, api_key: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    seen: set[str] = set()
    async with ScrapeBadger(api_key=api_key) as client:
        channel_id = await channel_id_of(client, args.channel) if args.channel else None
        continuation = None
        for page in range(1, args.pages + 1):
            if channel_id:
                result = await client.youtube.channels.get_videos(
                    channel_id, continuation=continuation, gl=args.gl
                )
                data = result.model_dump(mode="json")
                items = data.get("items") or []
            else:
                result = await client.youtube.search.search(
                    args.query,
                    type="video",
                    sort_by=args.sort_by,
                    upload_date=args.upload_date,
                    duration=args.duration,
                    gl=args.gl,
                    continuation=continuation,
                )
                data = result.model_dump(mode="json")
                items = data.get("results") or []
            new = 0
            for item in items:
                video_id = item.get("video_id")
                if item.get("type") not in (None, "video", "short") or not video_id:
                    continue
                if video_id in seen:
                    continue
                seen.add(video_id)
                # On a channel's own list the channel is the one asked for.
                rows.append(row(len(rows) + 1, item, args.channel if channel_id else None))
                new += 1
            print(f"page {page}: {new} videos", file=sys.stderr)
            continuation = data.get("continuation")
            if not new or not continuation:
                break
    return rows


def save(rows: list[dict[str, Any]], out: Path) -> None:
    if out.suffix.lower() == ".json":
        out.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
        return
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    args = parse_args()
    api_key = os.environ.get("SCRAPEBADGER_API_KEY")
    if not api_key:
        print(
            "Set SCRAPEBADGER_API_KEY first. Get a free key (1,000 credits, no card) at https://scrapebadger.com/auth/signup?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=youtube-scraper-api",
            file=sys.stderr,
        )
        return 2
    try:
        rows = asyncio.run(scrape(args, api_key))
    except AuthenticationError:
        print("The API key was not accepted. Check SCRAPEBADGER_API_KEY.", file=sys.stderr)
        return 1
    except InsufficientCreditsError:
        print("Out of credits. Top up at https://scrapebadger.com/pricing?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=youtube-scraper-api", file=sys.stderr)
        return 1
    except ScrapeBadgerError as exc:
        print(f"The request failed: {exc}", file=sys.stderr)
        return 1
    out = Path(args.out)
    save(rows, out)
    print(f"Saved {len(rows)} videos to {out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
