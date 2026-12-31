"""Save the transcripts of a YouTube channel, playlist or TikTok profile, one Markdown file per video.

    pip install requests
    python channel_to_markdown.py YOUR_KEY youtube.com/@TED 25
"""
import re
import sys
import time
from pathlib import Path

import requests

BASE = "https://bulkvideotranscript.com/api/v1"


def main(key, link, count=25, folder="transcripts"):
    web = requests.Session()
    web.headers["Authorization"] = f"Bearer {key}"

    def ask(method, path, **more):
        answer = web.request(method, BASE + path, timeout=60, **more)
        if not answer.ok:
            sys.exit(answer.json()["error"]["message"])
        return answer.json()

    run = ask("POST", "/bulk", json={"url": link, "max_videos": int(count)})["run_id"]
    while (state := ask("GET", f"/bulk/{run}"))["status"] in ("listing", "running"):
        print(f"{state['counts'].get('done', 0)} of {state['total']} ready", flush=True)
        time.sleep(3)

    out, cursor, saved = Path(folder), 0, 0
    out.mkdir(exist_ok=True)
    while cursor is not None:
        page = ask("GET", f"/bulk/{run}/results", params={"include": "text", "cursor": cursor})
        for video in page["results"]:
            if "text" in video:
                name = re.sub(r"[^\w \-]+", "", video["title"]).strip()[:80] or video["video_id"]
                (out / f"{video['pos']:03} {name}.md").write_text(
                    f"# {video['title']}\n\n{video['url']}\n\n{video['text']}\n", encoding="utf-8")
                saved += 1
        cursor = page["next_cursor"]
    print(f"Saved {saved} transcripts in {out}/")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(*sys.argv[1:4])
