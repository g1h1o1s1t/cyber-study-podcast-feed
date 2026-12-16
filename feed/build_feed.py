"""Build feed/podcast.xml and the landing page (index.html) from feed/episodes.json.

Usage (from the repo root):
    python3 feed/build_feed.py . https://g1h1o1s1t.github.io/cyber-study-podcast-feed
Requires: pip install mutagen
"""
import json, os, sys, html
from datetime import datetime, timezone
from email.utils import format_datetime
from mutagen.mp3 import MP3

repo, base = sys.argv[1], sys.argv[2].rstrip("/")
meta = json.load(open(os.path.join(repo, "feed", "episodes.json")))
show = meta["show"]
only = set(filter(None, os.environ.get("ONLY", "").split(",")))  # optional: publish just these IDs
eps = sorted((e for e in meta["episodes"]
              if os.path.exists(os.path.join(repo, e["file"])) and (not only or e["id"] in only)),
             key=lambda e: e["date"], reverse=True)
esc = lambda s: html.escape(s, quote=True)
feed_url = f"{base}/feed/podcast.xml"
cover_url = f"{base}/feed/cover.jpg"


def hms(sec):
    sec = int(round(sec))
    return f"{sec // 3600:02d}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


items, rows = [], []
for e in eps:
    path = os.path.join(repo, e["file"])
    size = os.path.getsize(path)
    dur = MP3(path).info.length
    dt = datetime.fromisoformat(e["date"]).replace(tzinfo=timezone.utc)
    url = f"{base}/{e['file']}"
    sub = f"{e['folder']}/" if e.get("folder") else ""
    notes = f"{base}/episodes/{sub}{e['id']}.md"
    items.append(f"""    <item>
      <title>{esc(e['title'])}</title>
      <description>{esc(e['description'])}</description>
      <itunes:summary>{esc(e['description'])}</itunes:summary>
      <link>{esc(notes)}</link>
      <enclosure url="{esc(url)}" length="{size}" type="audio/mpeg"/>
      <guid isPermaLink="false">{esc(e['id'])}</guid>
      <pubDate>{format_datetime(dt)}</pubDate>
      <itunes:duration>{hms(dur)}</itunes:duration>
      <itunes:episode>{e['number']}</itunes:episode>
      <itunes:episodeType>{e.get('type', 'full')}</itunes:episodeType>
      <itunes:explicit>false</itunes:explicit>
    </item>""")
    rows.append(
        f"<li><strong>{esc(e['title'])}</strong> <span>{e['id']} · {hms(dur)}</span>"
        f"<p>{esc(e['description'])}</p></li>"
    )

now = format_datetime(datetime.now(timezone.utc))
feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:googleplay="http://www.google.com/schemas/play-podcasts/1.0">
  <channel>
    <title>{esc(show['title'])}</title>
    <link>{base}/</link>
    <atom:link href="{feed_url}" rel="self" type="application/rss+xml"/>
    <description>{esc(show['description'])}</description>
    <language>en-us</language>
    <lastBuildDate>{now}</lastBuildDate>
    <itunes:author>{esc(show['author'])}</itunes:author>
    <itunes:image href="{cover_url}"/>
    <image><url>{cover_url}</url><title>{esc(show['title'])}</title><link>{base}/</link></image>
    <itunes:category text="Education"/>
    <itunes:explicit>false</itunes:explicit>
    <itunes:type>episodic</itunes:type>
    <itunes:block>Yes</itunes:block>
    <googleplay:block>yes</googleplay:block>
{chr(10).join(items)}
  </channel>
</rss>
"""
open(os.path.join(repo, "feed", "podcast.xml"), "w").write(feed)

page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{esc(show['title'])}</title>
<style>
:root{{--bg:#0e1b2d;--ink:#f2ede4;--acc:#f2a541;--dim:#a0b0c4}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}}
main{{max-width:640px;margin:0 auto;padding:32px 16px}}
img{{width:160px;border-radius:12px}} h1{{margin:16px 0 4px}} p{{color:var(--dim)}}
code{{display:block;background:#1a2a40;padding:12px;border-radius:8px;word-break:break-all;color:var(--acc)}}
ul{{list-style:none;padding:0}} li{{border-top:1px solid #23364f;padding:12px 0}} li span{{color:var(--dim);font-size:14px}}
li p{{margin:4px 0 0}}
</style></head><body><main>
<img src="feed/cover.jpg" alt="">
<h1>{esc(show['title'])}</h1><p>{esc(show['description'])}</p>
<p>Subscribe in your podcast app with this feed URL:</p><code>{feed_url}</code>
<h2>Episodes</h2><ul>{''.join(rows)}</ul>
</main></body></html>
"""
open(os.path.join(repo, "index.html"), "w").write(page)
print(f"feed/podcast.xml: {len(eps)} episode(s)")
