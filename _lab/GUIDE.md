# Lab editing guide

## Generators (run from the repo root)
`python3 _lab/graphics.py && python3 _lab/build.py && python3 _lab/pages.py && python3 _lab/extras.py`

- `graphics.py` writes the three SVG diagrams in `img/` (the operating model includes the Brian Selzer label).
- `build.py` writes `lab/` from `data.json`.
- `pages.py` writes Strategy, Studio and the advisory stub.
- `extras.py` writes `insights/speaking/`. Edit its TOPICS, RECENT and PAST lists to change that page.
- Hand-edited pages: `index.html`, `contact.html`, `work.html`, `insights.html`, `playablesystems.html`.
- The three Lab research-area images live in `img/lab/` as 800 and 1200 px WebP pairs and are placed in `build.py` (`build_hub`).
- Footer year is set in `shared.py` and in each hand-edited page.

All Lab content lives in `_lab/data.json`. Pages are generated, so never edit `lab/` by hand.

1. Edit `_lab/data.json`.
2. Run `python3 _lab/build.py`.
3. Commit the changed files under `lab/` along with `_lab/data.json`.

## Add approved art
Put a WebP (and a 1200x630 JPG named `img/og-lab-<slug>.jpg` for sharing) in `img/`, then set the project's `"image"` field to its path. The typographic plate is replaced by the image. Only add art Brian has approved for a public repo. Record source, creator, AI-assisted status and permission in the asset checklist first.

## Add a journal entry
Add an object to the `journal` array: `date` (YYYY-MM-DD), `project` (slug), `format` (for example "Design decision", "Project milestone"), `title`, `summary`. Newest first is not required; the build sorts by date.

## Add a demo
Only add a demo that works, is approved and touches no private data. Add a section to the project and a CTA with kind "primary" labelled "Try prototype". Label scripted concepts as concept demos.

## Add a product
Use the `.lab-product` pattern in `lab.css` (title, IP, image, description, price, availability, format, preview, refund and fulfilment note, rights). Add a Buy button only when the product is real, the price is approved and the external checkout URL has been verified.

## Status labels
In development, Visual exploration, Prototype, Playable prototype, Released.

## Keep out of the public repo
Full story bibles, unrevealed mythology, private commercial terms, unapproved artwork and anything about private systems or tools that are not public products.
