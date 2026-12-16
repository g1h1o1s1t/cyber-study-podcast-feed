# Cyber Study Podcast Feed

An RSS feed and study-podcast project for Security+, mission assurance, and cybersecurity topics, supporting preparation for an MS in Cybersecurity at Augusta University.

## Subscribe

**Feed URL:** https://g1h1o1s1t.github.io/cyber-study-podcast-feed/feed/podcast.xml

In Podcast Addict: tap **+**, choose **RSS feed**, paste the URL, and tap **Add**.

The show is *The Panel: Cyber Study Sessions*. Its format, cast, and joke rules are in [SHOW-BIBLE.md](SHOW-BIBLE.md). The feed is marked `itunes:block` and `robots.txt` disallows crawling, so it stays out of podcast directories and search engines, but anyone with the URL can listen.

## Publishing an episode

1. Write `episodes/ID.md` (script lines as `**NAME:** text`) and `sources/ID.md`.
2. Render the audio: `python3 feed/render_episode.py . ID <kokoro-model-dir>` (writes `audio/ID.mp3`).
3. Add the episode to `feed/episodes.json`.
4. Rebuild the feed: `python3 feed/build_feed.py . https://g1h1o1s1t.github.io/cyber-study-podcast-feed`
5. Commit and push. GitHub Pages serves the updated feed within a few minutes.

## Repository layout

```text
topics/       Study outlines and topic-specific learning notes
episodes/     Episode scripts, outlines, and show notes
sources/      Source records and citations for episodes
audio/        Finished podcast audio, named to match episode IDs
feed/         RSS feed files and feed-generation notes
```

Keep episode artifacts linked with a shared ID. For example, `episodes/security-plus/SECPLUS-001.md`, `sources/security-plus/SECPLUS-001.md`, and `audio/security-plus/SECPLUS-001.mp3` refer to the same episode. Each course or certification gets its own subfolder in all three. Use `feed/podcast.xml` for the published RSS feed when it is ready.

## Topics

- [Security+](topics/security-plus/)
- [MS in Information Security Management](topics/msism/): the seven remaining courses, with reading lists and episode plans
- [Mission Assurance](topics/mission-assurance/)
- [Cybersecurity](topics/cybersecurity/)

Before publishing, verify technical claims against current authoritative sources and include citations. Check that you have permission to distribute any source material and audio. Keep credentials, private feed tokens, and other secrets out of the repository.

## Credits

- **Voices:** Kokoro TTS (Apache 2.0) voices am_santa, bf_isabella, af_sky, bm_george, am_onyx.
- **Music:** original intro, outro, and bumper (`feed/compose_music.py`), performed with the FluidR3 General MIDI soundfont (MIT license).
- **Laughter** (clips kept out of this repo):
  - "big crowd laughter" by kyster — https://freesound.org/s/124028/
  - "laugh 1 pun dad joke" by jayfrosting — https://freesound.org/s/333403/
  - "AF crowd small laugh 2" by mglennsound — https://freesound.org/s/678669/
  - "soft laughing" by Reitanna (freesound_community), Pixabay Content License — https://pixabay.com/sound-effects/people-soft-laughing-6445/
  - "Sound Effect - Baby Laughing 01" by ScottishPerson, Pixabay Content License — https://pixabay.com/sound-effects/people-sound-effect-baby-laughing-01-237186/
- **Topic ding** (kept out of this repo): "dingaling" by morrisjm — https://freesound.org/s/268756/
