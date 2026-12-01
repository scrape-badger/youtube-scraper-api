// Get related videos with the ScrapeBadger YouTube Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/related.mjs  (Node.js 18+)

const videoId = 'dQw4w9WgXcQ';

const response = await fetch(`https://scrapebadger.com/v1/youtube/videos/${encodeURIComponent(videoId)}/related`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
