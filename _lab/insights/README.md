# Insights, connected to Substack

Source of truth is the Substack publication. The site only keeps metadata (title, subtitle, canonical link, date, cover image). Article bodies are never stored.

| File | Role |
|---|---|
| `config.json` | Pinned article (`pinned` = the slug at the end of the Substack URL), number of latest posts, image widths |
| `sync.py` | Reads the RSS feed, validates it, updates `cache.json` and downloads covers to `img/insights/`. On any failure it changes nothing |
| `cache.json` | Last-known-good copy of the post metadata |
| `render.py` | Writes the featured card and latest list into `insights.html` between the `insights:start` and `insights:end` markers |
| `proposed/insights-sync.yml` | Proposed hourly GitHub Action. Not active |
| `fixtures/` | Test feeds (seed, edge cases, broken) |

Run locally: `python3 _lab/insights/sync.py && python3 _lab/insights/render.py`
Safe test against the live feed without writing anything: `python3 _lab/insights/sync.py --dry-run`
Featured article: the newest written post by default (`"pinned": ""`). To pin another, put its slug in `"pinned"`; clear it to go back to newest. Then run `render.py` (or let the next sync do it). The featured post is never repeated in the list below it.

Wording is kept exactly as published (only numeric character codes in the feed are decoded). Artwork disclosures are shown only for slugs listed in `"artwork_disclosures"`; the sync warns when a new cover caption mentions AI so you can confirm one.

Rules enforced in code: links must be on brianselzer.substack.com and contain `/p/`; images must come from Substack's image hosts; podcast, video and note items are skipped; fewer than 3 posts in a response is treated as a failed fetch.
