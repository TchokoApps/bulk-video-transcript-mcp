# Bulk Video Transcript: MCP server and API examples

Give an AI assistant the transcripts of YouTube videos, playlists and whole channels, and of TikTok videos and profiles.

This repository holds setup steps and a small example. The service itself is hosted at https://bulkvideotranscript.com.

## Connect

Server address, for any client that supports remote MCP servers with OAuth:

```
https://bulkvideotranscript.com/mcp
```

A page opens in your browser. Sign in, or create a free account, and press **Allow**. There is no key to copy.

**Claude (web, desktop, phone):** Settings, Connectors, Add custom connector, paste the address.

**Claude Code:**

```
claude mcp add --transport http bulk-video-transcript https://bulkvideotranscript.com/mcp
```

Then type `/mcp` and choose Authenticate.

**Clients without OAuth:** create an API key in the [app](https://bulkvideotranscript.com/app#connect) and send it as `Authorization: Bearer YOUR_KEY`. Steps for Cursor, VS Code, Codex, Gemini CLI, n8n and Make are on the [integrations pages](https://bulkvideotranscript.com/integrations).

## Tools

| Tool | What it does | Uses credits |
|---|---|---|
| `get_transcript` | Transcript of one video | 1 for a new transcript |
| `get_transcripts` | Up to 20 transcripts | 1 for each new transcript |
| `search_youtube` | Search YouTube videos | No |
| `get_channel_videos` | List a channel or a TikTok profile | No |
| `get_playlist_videos` | List a playlist | No |
| `get_latest_videos` | Newest uploads | No |
| `start_bulk_extract` | Fetch a whole channel, playlist or profile in the background | 1 for each new transcript |
| `get_bulk_status` | Progress of a bulk run | No |
| `list_bulk_results` | Read the results | No |
| `get_credits` | Credits left | No |

Transcribing a TikTok video without captions costs 2 more credits for each started minute, and only happens if you ask for it.

## Things to ask

- Get the last five videos from @TED and tell me what they have in common.
- Which videos in this playlist mention photosynthesis? Give me the links.
- Read this talk and list every tool the speaker recommends.

## Use the API without MCP

See [`channel_to_markdown.py`](channel_to_markdown.py): it fetches a whole channel and writes one Markdown file per video. The full reference is at https://bulkvideotranscript.com/docs.

## Price

30 transcripts are free. After that you buy credits once; there is no subscription and credits don't expire. Videos without captions are not charged.

## Limits

120 requests a minute for each key, 2 bulk runs at a time, 1,000 videos per run. Private and age-restricted videos can't be read.

Independent project, not affiliated with YouTube, Google or TikTok. Questions: contact@bulkvideotranscript.com
