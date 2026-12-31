"""Fetches transcripts through the Bulk Video Transcript API and stores one row per video."""
import asyncio
import os

import httpx
from apify import Actor

BASE = os.environ.get("BVT_BASE", "https://bulkvideotranscript.com") + "/api/v1"
FIELDS = ("video_id", "title", "channel", "url", "status", "error", "words", "duration", "text", "segments")
WAITS = (2, 5, 15, 30)


class Refused(Exception):
    """The service answered with a clear no. Trying again would not help."""


async def ask(http, method, path, **more):
    for wait in (*WAITS, None):
        try:
            r = await http.request(method, BASE + path, **more)
        except httpx.TransportError as e:
            # A repeated POST could start a second run, so only reading is tried again.
            if wait is None or method != "GET":
                raise Refused(f"Could not reach bulkvideotranscript.com ({type(e).__name__}).") from None
        else:
            if r.status_code < 400:
                return r.json()
            try:
                error = r.json()["error"]
            except (ValueError, KeyError, TypeError):
                error = dict(code=str(r.status_code), message=f"The service answered with status {r.status_code}.")
            if wait is None or not (r.status_code == 429 or r.status_code >= 500 and method == "GET"):
                raise Refused(error["message"])
        await asyncio.sleep(wait)


async def work(given):
    urls = [u.strip() for u in given.get("urls") or [] if isinstance(u, str) and u.strip()]
    key = (given.get("apiKey") or "").strip()
    if not urls:
        raise Refused("Add at least one link.")
    if not key:
        raise Refused("Add your API key. Create one for free at https://bulkvideotranscript.com/app on the page MCP & API.")
    state = await Actor.get_value("STATE") or {}  # set when Apify moved this run to another machine
    async with httpx.AsyncClient(timeout=60, headers={"Authorization": f"Bearer {key}"}) as http:
        if not state:
            body = dict(urls=urls, max_videos=given.get("maxVideos") or 10, start_at=given.get("startAt") or 1,
                        content=given.get("content") or "videos", listen=bool(given.get("listen")))
            if given.get("language"):
                body["language"] = given["language"]
            state = dict(run_id=(await ask(http, "POST", "/bulk", json=body))["run_id"], cursor=0)
            await Actor.set_value("STATE", state)
        while True:
            run = await ask(http, "GET", f"/bulk/{state['run_id']}")
            await Actor.set_status_message(f"{run.get('title') or 'Reading'}: {run['status']}")
            if run["status"] not in ("listing", "running"):
                break
            await asyncio.sleep(3)
        if run["status"] == "failed":
            raise Refused(run.get("error") or "The run failed.")
        include = "segments" if given.get("includeSegments") else "text"
        while state["cursor"] is not None:
            page = await ask(http, "GET", f"/bulk/{state['run_id']}/results", params=dict(include=include, cursor=state["cursor"]))
            await Actor.push_data([{k: v.get(k) for k in FIELDS if k in v or k != "segments"} for v in page["results"]])
            for v in page["results"]:
                state[v["status"]] = state.get(v["status"], 0) + 1
            state["cursor"] = page["next_cursor"]
            await Actor.set_value("STATE", state)
    ready = state.get("done", 0) + state.get("cached", 0)
    rest = ", ".join(f"{state[k]} {name}" for k, name in (("no_captions", "without captions"), ("failed", "failed"), ("no_credits", "without credits left"), ("stopped", "stopped")) if state.get(k))
    return f"{ready} transcripts ready" + (f", {rest}." if rest else ".")


async def main():
    async with Actor:
        try:
            await Actor.exit(status_message=await work(await Actor.get_input() or {}))
        except Refused as e:
            await Actor.fail(status_message=str(e))


if __name__ == "__main__":
    asyncio.run(main())
