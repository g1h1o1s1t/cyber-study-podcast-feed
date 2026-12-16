# Cyber Study Podcast Feed

An RSS feed and study-podcast project for Security+, mission assurance, and cybersecurity topics, supporting preparation for an MS in Cybersecurity at Augusta University.

## Repository layout

```text
topics/       Study outlines and topic-specific learning notes
episodes/     Episode scripts, outlines, and show notes
sources/      Source records and citations for episodes
audio/        Finished podcast audio, named to match episode IDs
feed/         RSS feed files and feed-generation notes
```

Keep episode artifacts linked with a shared ID. For example, `episodes/SECPLUS-001.md`, `sources/SECPLUS-001.md`, and `audio/SECPLUS-001.mp3` refer to the same episode. Use `feed/podcast.xml` for the published RSS feed when it is ready.

## Topics

- [Security+](topics/security-plus/)
- [Mission Assurance](topics/mission-assurance/)
- [Cybersecurity](topics/cybersecurity/)

Before publishing, verify technical claims against current authoritative sources and include citations. Check that you have permission to distribute any source material and audio. Keep credentials, private feed tokens, and other secrets out of the repository.
