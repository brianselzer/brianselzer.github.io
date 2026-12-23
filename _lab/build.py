#!/usr/bin/env python3
"""Builds the static Lab pages from data.json. Run from the repo root: python3 _lab/build.py
Writes: lab/index.html, lab/<slug>/index.html, lab/journal/index.html, lab.html (redirect stub).
No dependencies beyond the standard library."""
import json, html, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "_lab", "data.json"), encoding="utf-8"))
SITE, SUB, EMAIL = D["site"], D["substack"], D["email"]
P = {p["slug"]: p for p in D["projects"]}
MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"]

def nice(d):
    y, m, dd = d.split("-")
    return f"{MONTHS[int(m)-1]} {int(dd)}, {y}"

def href(h):
    return h.replace("SUBSTACK", SUB).replace("EMAIL", EMAIL)

def ext(h):
    return ' target="_blank" rel="noopener"' if h.startswith("http") else ""

def theme(p):
    t = p["theme"]
    return f'--lab-from:{t["from"]};--lab-to:{t["to"]};--lab-accent:{t["accent"]}'

NAV = '''<a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap nav__in">
 <a class="brand" href="/" aria-label="Brian Selzer, BlueSe7en, home"><img class="brand__logo" src="/logo.svg" width="179" height="44" alt="Brian Selzer, BlueSe7en"/></a>
 <nav class="nav__links" id="menu" aria-label="Primary">
  <a href="/work.html">Work</a><a href="/index.html#capabilities">Capabilities</a><a href="/lab/" aria-current="page">Lab</a><a href="/insights.html">Insights</a><a href="/index.html#about">About</a>
 </nav>
 <a class="nav__cta" href="/contact.html" data-event="nav_lets_talk_click">Let&rsquo;s Talk</a>
 <button class="nav__toggle" aria-expanded="false" aria-controls="menu" aria-label="Menu">&#9776;</button>
</div></header>'''

FOOT = '''<footer><div class="wrap"><span>&copy; 2026 Brian Selzer &middot; BlueSe7en &middot; Los Angeles</span><span><a href="/index.html#capabilities">Capabilities</a><a href="/work.html">Work</a><a href="/index.html#leadership">Executive &amp; Fractional Leadership</a><a href="/advisory.html">Advisory</a><a href="/playablesystems.html">Playable Systems</a><a href="/insights.html">Insights</a><a href="/lab/">Lab</a><a href="/contact.html">Let&rsquo;s Talk</a></span></div></footer>
<script src="/home.js" defer></script>'''

def head(title, desc, path, og="/img/og-bluese7en.jpg"):
    url = f"{SITE}{path}"
    return f'''<!doctype html>
<html lang="en" data-type="A">
<head>
<meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}"/>
<meta name="theme-color" content="#080B12"/>
<link rel="canonical" href="{url}"/>
<link rel="icon" href="/favicon.svg" type="image/svg+xml"/>
<meta property="og:type" content="website"/><meta property="og:url" content="{url}"/>
<meta property="og:title" content="{html.escape(title)}"/><meta property="og:description" content="{html.escape(desc)}"/>
<meta property="og:image" content="{SITE}{og}"/><meta property="og:image:width" content="1200"/><meta property="og:image:height" content="630"/>
<meta name="twitter:card" content="summary_large_image"/>
<link rel="preload" href="/fonts/inter-tight-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin/>
<link rel="stylesheet" href="/tokens.css"/><link rel="stylesheet" href="/home.css"/><link rel="stylesheet" href="/v2.css"/><link rel="stylesheet" href="/lab.css"/>
</head>
<body>
'''

def og_for(slug):
    return f"/img/og-lab-{slug}.jpg" if os.path.exists(os.path.join(ROOT, "img", f"og-lab-{slug}.jpg")) else "/img/og-bluese7en.jpg"

def plate(p, cls="", word=None):
    """Typographic plate, or the approved image when data.json has an 'image' entry."""
    img = p.get("image")
    if img:
        return (f'<figure class="lab-plate lab-plate--img {cls}" style="{theme(p)}"><img src="{img["src"]}" width="{img["w"]}" height="{img["h"]}" '
                f'alt="{html.escape(img["alt"])}" loading="lazy" decoding="async"/></figure>')
    return (f'<div class="lab-plate {cls}" style="{theme(p)}" aria-hidden="true"><span class="lab-plate__word{" lab-plate__word--tag" if word is None else ""}">{p["tagline"] if word is None else word}</span></div>')

def status(p):
    return f'<span class="lab-status">{p["status"]}</span>'

def journal_items(entries, limit=None, h="h3"):
    out = []
    for e in (entries[:limit] if limit else entries):
        pr = P[e["project"]]
        out.append(f'<li class="lab-j__item"><time datetime="{e["date"]}">{nice(e["date"])}</time>'
                   f'<div><p class="lab-j__meta"><a href="/lab/{pr["slug"]}/">{pr["name"]}</a> &middot; {e["format"]}</p>'
                   f'<{h}>{e["title"]}</{h}><p>{e["summary"]}</p></div></li>')
    return '<ol class="lab-j">' + "".join(out) + "</ol>"

def entries_sorted():
    return sorted(D["journal"], key=lambda e: e["date"], reverse=True)

def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)

def card_world(p, lead=False):
    cls = "lab-card lab-card--lead" if lead else "lab-card"
    tag = f'<p class="lab-card__tag">{p["tagline"]}</p>' if p.get("image") else ""
    return (f'<article class="{cls}" style="{theme(p)}">{plate(p)}<div class="lab-card__body">{status(p)}<h3>{p["name"]}</h3>'
            f'{tag}<p>{p["cardline"]}</p>'
            f'<a class="lab-more" href="/lab/{p["slug"]}/" data-event="lab_card_{p["slug"].replace("-","_")}">Explore {p["name"]} &rarr;</a></div></article>')

def build_hub():
    h = D["hub"]
    worlds = [P["ultrobots"], P["astrosquid"], P["rezdom"]]
    m = P["designing-marshall"]
    s = head("The Lab | BlueSe7en", "An independent creative lab developing original entertainment worlds, intelligent characters and new experiences where humanity meets technology.", "/lab/", "/img/og-lab.jpg")
    s += NAV + '\n<main id="main">\n'
    s += f'''<section class="lab-hero"><div class="wrap"><p class="label lab-hero__k">{h["kicker"]}</p><h1>{h["h1"]}</h1><p class="lab-hero__sub">{h["sub"]}</p><p class="lab-hero__sub2">{h["sub2"]}</p></div></section>
<section class="lab-sec surf-dark" id="worlds"><div class="wrap"><div class="lab-head"><p class="v2-kick v2-kick--dark">Original worlds &amp; IP</p><h2>Worlds I am building.</h2></div>
<div class="lab-grid">{card_world(worlds[0], True)}{card_world(worlds[1])}{card_world(worlds[2])}</div></div></section>
<section class="lab-sec lab-sec--rd" id="experiments"><div class="wrap"><div class="lab-head"><p class="v2-kick v2-kick--dark">Experiments in intelligence &amp; play</p><h2>Characters that think.</h2></div>
<article class="lab-card lab-card--rd" style="{theme(m)}">{plate(m)}<div class="lab-card__body">{status(m)}<h3>{m["name"]}</h3><p>{m["cardline"]}</p><p>{m["descriptor"]}</p><a class="lab-more" href="/lab/{m["slug"]}/" data-event="lab_card_designing_marshall">Read the case study &rarr;</a></div></article></div></section>
<section class="lab-sec surf-dark" id="journal"><div class="wrap"><div class="lab-head lab-head--row"><div><p class="v2-kick v2-kick--dark">Development journal</p><h2>Latest from the workshop.</h2></div><a class="lab-more" href="/lab/journal/" data-event="lab_journal_all">All updates &rarr;</a></div>
{journal_items(entries_sorted(), 3)}</div></section>
<section class="lab-sec surf-light" id="collaborate"><div class="wrap lab-collab"><div><p class="v2-kick">Collaboration &amp; updates</p><h2>Follow along, or start a conversation.</h2></div>
<div class="lab-collab__act"><p>New characters, design decisions and experiments go out through my Substack. If you work in publishing, education, licensing, investment or production and one of these worlds sparks something, I would like to hear about it.</p>
<p class="lab-cta"><a class="btn btn--ink" href="{SUB}" target="_blank" rel="noopener" data-event="lab_follow_substack">Follow on Substack</a>
<a class="btn btn--oink" href="mailto:{EMAIL}?subject=Lab%20collaboration%20inquiry&amp;body=Name%20and%20organization%3A%0AWhich%20project%3A%0AWhat%20you%20have%20in%20mind%3A" data-event="lab_inquiry_general">Discuss a collaboration</a></p></div></div></section>
<section class="c-cta"><div class="wrap c-cta__in"><div><h2>Looking for strategy or production leadership?</h2><p class="v2-cta__sub">The Lab is where I build my own ideas. BlueSe7en is where I help yours.</p></div>
<div class="c-cta__act"><a class="btn btn--ink" href="/contact.html" data-event="lab_close_lets_talk">Let&rsquo;s Talk</a></div></div></section>
</main>
''' + FOOT + "\n</body></html>\n"
    write("lab/index.html", s)

def build_project(p):
    others = [q for q in D["projects"] if q["slug"] != p["slug"]]
    s = head(f'{p["name"]} | BlueSe7en Lab', p["meta"], f'/lab/{p["slug"]}/', og_for(p["slug"]))
    s += NAV + '\n<main id="main">\n'
    s += f'''<section class="lab-phero{" lab-phero--text" if not p.get("image") else ""}" style="{theme(p)}"><div class="wrap lab-phero__in"><div class="lab-phero__txt"><p class="lab-crumb"><a href="/lab/">The Lab</a></p>{status(p)}<h1>{p["name"]}</h1><p class="lab-phero__tag">{p["tagline"]}</p><p class="lab-phero__desc">{p["descriptor"]}</p></div>{plate(p, "lab-plate--hero") if p.get("image") else ""}</div></section>
<section class="lab-body surf-dark"><div class="wrap lab-body__in">'''
    for sec in p["sections"]:
        s += f'<div class="lab-block"><h2>{sec["title"]}</h2><div class="lab-block__c">'
        for para in sec.get("paras", []):
            s += f"<p>{para}</p>"
        if sec.get("cast"):
            s += '<dl class="lab-cast">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in sec["cast"]) + "</dl>"
        if sec.get("list"):
            s += '<ul class="lab-list">' + "".join(f"<li>{i}</li>" for i in sec["list"]) + "</ul>"
        if sec.get("rows"):
            s += '<dl class="lab-rows">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in sec["rows"]) + "</dl>"
        if sec.get("note"):
            s += f'<p class="lab-note">{sec["note"]}</p>'
        s += "</div></div>"
    s += "</div></section>\n"
    ents = [e for e in entries_sorted() if e["project"] == p["slug"]]
    if ents:
        s += f'<section class="lab-sec surf-dark lab-sec--tight"><div class="wrap"><div class="lab-head"><h2>Development journal</h2></div>{journal_items(ents)}</div></section>\n'
    ctas = "".join(f'<a class="btn {"btn--sig" if c["kind"]=="primary" else "btn--line"}" href="{href(c["href"])}"{ext(href(c["href"]))} data-event="{c["event"]}">{c["label"]}</a>' for c in p["ctas"])
    s += f'''<section class="lab-sec surf-dark lab-sec--cta"><div class="wrap"><h2>Interested in {p["name"]}?</h2><p class="lab-cta">{ctas}</p></div></section>
<section class="lab-sec surf-light lab-sec--tight"><div class="wrap"><p class="v2-kick">More from the Lab</p><ul class="lab-others">'''
    for q in others:
        s += f'<li><a href="/lab/{q["slug"]}/" data-event="lab_other_{q["slug"].replace("-","_")}"><span>{q["name"]}</span><em>{q["tagline"]}</em></a></li>'
    s += '</ul><p><a class="lab-more lab-more--dark" href="/lab/">Back to the Lab &rarr;</a></p></div></section>\n</main>\n' + FOOT + "\n</body></html>\n"
    write(f'lab/{p["slug"]}/index.html', s)

def build_journal():
    s = head("Development journal | BlueSe7en Lab", "Dated updates, design decisions and milestones from the BlueSe7en Lab.", "/lab/journal/", "/img/og-lab.jpg")
    s += NAV + '\n<main id="main">\n'
    s += f'''<section class="lab-hero lab-hero--short"><div class="wrap"><p class="lab-crumb"><a href="/lab/">The Lab</a></p><h1>Development <span class="acc">journal.</span></h1><p class="lab-hero__sub">Dated notes on what I am making, what I decided and what changed.</p></div></section>
<section class="lab-sec surf-dark"><div class="wrap">{journal_items(entries_sorted(), None, "h2")}<p class="lab-cta"><a class="btn btn--sig" href="{SUB}" target="_blank" rel="noopener" data-event="lab_follow_substack_journal">Follow on Substack</a></p></div></section>
</main>
''' + FOOT + "\n</body></html>\n"
    write("lab/journal/index.html", s)

def build_stub():
    write("lab.html", f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>The Lab | BlueSe7en</title>
<link rel="canonical" href="{SITE}/lab/"/>
<meta http-equiv="refresh" content="0; url=/lab/"/>
<meta name="robots" content="noindex"/>
<script>location.replace("/lab/");</script>
</head><body><p>The Lab has moved to <a href="/lab/">brianselzer.com/lab/</a>.</p></body></html>
''')

if __name__ == "__main__":
    build_hub()
    for p in D["projects"]:
        build_project(p)
    build_journal()
    build_stub()
    print("built")
