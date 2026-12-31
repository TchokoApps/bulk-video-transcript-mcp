## What does this Actor do?

It turns YouTube channels, playlists and TikTok profiles into text. Paste one or more links, choose how many videos you want, and get one row per video with the full transcript, title, channel, link, length and status.

It works through [Bulk Video Transcript](https://bulkvideotranscript.com), so you need a free API key from there.

## How to use it

1. Create a free account at [bulkvideotranscript.com/app](https://bulkvideotranscript.com/app). No card is needed.
2. Open **MCP & API** and create a key. It is shown once, so copy it straight away.
3. Paste the key and your links into the input of this Actor and press **Start**.

Links can be a channel (`https://www.youtube.com/@NASA`), a playlist, a video, a Short, or a TikTok profile or video.

## What does it cost?

This Actor adds no price of its own. You pay Apify for the little computing time it uses, and one Bulk Video Transcript credit for each new transcript.

- The first 30 transcripts are free.
- After that you buy credits once. There is no subscription, and credits don't expire. See the [prices](https://bulkvideotranscript.com/#pricing).
- Videos without captions and failed videos cost nothing.
- Videos you already have cost nothing the second time.
- Transcribing the sound of a TikTok video without captions costs 2 more credits for each started minute. This is off unless you turn it on.

## Example of a row

```json
{
  "video_id": "aZEWgsQIHMI",
  "title": "Coming Up at NASA in 2027",
  "channel": "NASA",
  "url": "https://www.youtube.com/watch?v=aZEWgsQIHMI",
  "status": "done",
  "error": null,
  "words": 263,
  "duration": 92,
  "text": "..."
}
```

`status` is `done`, `cached` (it was already in your library), `no_captions`, `failed`, `no_credits` or `stopped`.

## What people use it for

- Searching everything a channel has said about a topic
- Giving a course or podcast to an AI assistant as a source
- Building a text dataset for research
- Collecting new videos regularly: put the Actor on a schedule, and only new videos use credits

## Good to know

- YouTube videos are read from their captions. A YouTube video without captions has no transcript.
- One run holds up to 1,000 videos. For more, run again with **Start at video number** set to 1001.
- Private videos, playlists and profiles can't be read.
- Transcripts belong to the creators. Check that you may use them the way you plan.

Questions or a problem? Use the **Issues** tab or write to contact@bulkvideotranscript.com.

This Actor is not affiliated with YouTube, Google or TikTok.
