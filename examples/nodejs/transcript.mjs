// Get a video transcript with the ScrapeBadger YouTube Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/transcript.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/endpoint/youtube/video-transcript

const videoId = 'dQw4w9WgXcQ';

const response = await fetch(`https://scrapebadger.com/v1/youtube/videos/${encodeURIComponent(videoId)}/transcript`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
