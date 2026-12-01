// Get a Short with the ScrapeBadger YouTube Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/short.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/short

const videoId = 'Ti7BtGlBcso';

const response = await fetch(`https://scrapebadger.com/v1/youtube/shorts/${encodeURIComponent(videoId)}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
