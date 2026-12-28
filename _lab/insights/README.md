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
Change the featured article: edit `"pinned"` in `config.json`, then run `render.py` (or push; the next sync renders it).

Rules enforced in code: links must be on brianselzer.substack.com and contain `/p/`; images must come from Substack's image hosts; podcast, video and note items are skipped; fewer than 3 posts in a response is treated as a failed fetch.
