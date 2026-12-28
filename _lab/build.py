#!/usr/bin/env python3
"""Builds the Lab pages from _lab/data.json. Run from the repo root: python3 _lab/build.py
Writes lab/index.html, lab/<slug>/index.html, lab/journal/index.html (only when approved entries exist) and the lab.html redirect stub.
Standard library only."""
import json, html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared import head as _head, nav, FOOT, TAIL, SITE, EMAIL
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "_lab", "data.json"), encoding="utf-8"))
SUB = D["substack"]
D["projects"] = [p for p in D["projects"] if not p.get("hidden")]
P = {p["slug"]: p for p in D["projects"]}
MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"]

def nice(d):
    y, m, dd = d.split("-"); return f"{MONTHS[int(m)-1]} {int(dd)}, {y}"
def href(h): return h.replace("SUBSTACK", SUB).replace("EMAIL", EMAIL)
def ext(h): return ' target="_blank" rel="noopener"' if h.startswith("http") else ""
def theme(p):
    t = p["theme"]; return f'--lab-from:{t["from"]};--lab-to:{t["to"]};--lab-accent:{t["accent"]}'
def og_for(slug):
    return f"/img/og-lab-{slug}.jpg" if os.path.exists(os.path.join(ROOT, "img", f"og-lab-{slug}.jpg")) else "/img/og-lab.jpg"
def head(title, desc, path, og="/img/og-lab.jpg"): return _head(title, desc, path, og)
def write(rel, text):
    path = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w", encoding="utf-8").write(text)
def approved(): return sorted([e for e in D["journal"] if e.get("approved")], key=lambda e: e["date"], reverse=True)

def plate(p, cls=""):
    """Typographic plate, or the approved image when data.json gives the project an 'image'."""
    img = p.get("image")
    if img:
        fit = " lab-plate--contain" if img.get("fit") == "contain" else ""
        return (f'<figure class="lab-plate lab-plate--img{fit} {cls}" style="{theme(p)}"><img src="{img["src"]}" width="{img["w"]}" height="{img["h"]}" '
                f'alt="{html.escape(img["alt"])}" loading="lazy" decoding="async"/></figure>')
    return f'<div class="lab-plate {cls}" style="{theme(p)}" aria-hidden="true"><span class="lab-plate__word">{p["name"]}</span></div>'

def status(p): return f'<span class="lab-status">{p["status"]}</span>'

def card(p, cls):
    tag = f'<p class="lab-card__tag">{p["tagline"]}</p>' if p.get("tagline") else ""
    slug = p["slug"].replace("-", "_")
    return (f'<article class="{cls}" style="{theme(p)}">{plate(p)}<div class="lab-card__body">{status(p)}<h3><a class="lab-card__link" href="/lab/{p["slug"]}/" data-event="lab_card_{slug}">{p["name"]}</a></h3>'
            f'{tag}<p>{p["cardline"]}</p><span class="lab-more" aria-hidden="true">Explore &rarr;</span></div></article>')

def notes(entries, h="h3"):
    out = "".join(f'<li class="lab-j__item"><time datetime="{e["date"]}">{nice(e["date"])}</time><div><p class="lab-j__meta">{P[e["project"]]["name"]} &middot; {e["format"]}</p><{h}>{e["title"]}</{h}><p>{e["summary"]}</p></div></li>' for e in entries)
    return f'<ol class="lab-j">{out}</ol>'

def build_hub():
    h = D["hub"]; w = [P["ultrobots"], P["astrosquid"]]
    s = head("The Lab | BlueSe7en", "Research and original creative development from BlueSe7en: playable worlds and fandom, intelligent character systems, and spatial computing.", "/lab/")
    s += nav("lab") + '\n<main id="main">\n'
    s += f'''<section class="lab-hero"><div class="wrap"><p class="label lab-hero__k">{h["kicker"]}</p><h1>{h["h1"]}</h1><p class="lab-hero__sub">{h["sub"]}</p></div></section>
<section class="lab-sec surf-dark lab-areas3"><div class="wrap"><div class="lab-head"><p class="v2-kick v2-kick--dark">Research areas</p></div>
<div class="lab-areas3__grid">
<article id="playable-worlds"><figure class="lab-a__fig"><img src="/img/lab/astro-squid-discovery-800.webp" srcset="/img/lab/astro-squid-discovery-800.webp 800w, /img/lab/astro-squid-discovery-1200.webp 1200w" sizes="(max-width:1023px) 92vw, 30vw" width="800" height="450" alt="Astro Squid kneels on an alien planet and discovers a small creature beneath a rock." loading="lazy" decoding="async"/><figcaption>Astro Squid &middot; Original IP in development</figcaption></figure><h2>Playable Worlds &amp; Fandom</h2>
<p class="lab-a__d">Exploring original characters and story worlds, game design, emerging storytelling tools and the future of audience participation.</p>
<p class="lab-a__s">Examples of this exploration</p>
<ul class="lab-a__proj">
<li><a href="/lab/astrosquid/" data-event="lab_card_astrosquid"><span class="lab-a__n">Astro Squid</span><span class="lab-a__l">Discovery, adaptation and invention through an original adventure property, with potential in illustrated storytelling and educational gaming.</span></a></li>
<li><a href="/lab/ultrobots/" data-event="lab_card_ultrobots"><span class="lab-a__n">Ultrobots</span><span class="lab-a__st">In development</span><span class="lab-a__l">Our evolving relationship with intelligent machines, human agency and the idea of Ultimate Love Technology.</span></a></li>
</ul></article>
<article id="character-systems"><figure class="lab-a__fig"><img src="/img/lab/intelligent-character-rover-800.webp" srcset="/img/lab/intelligent-character-rover-800.webp 800w, /img/lab/intelligent-character-rover-1200.webp 1200w" sizes="(max-width:1023px) 92vw, 30vw" width="800" height="450" alt="An expressive digital character guides a person wearing smart glasses through a model rover assembly." loading="lazy" decoding="async"/><figcaption>Concept study &middot; Contextual AI guidance</figcaption></figure><h2>Intelligent Character Systems</h2>
<p class="lab-a__d">Exploring AI personalities, memory and contextual intelligence, and how characters can become more meaningful companions, mentors and interactive interfaces.</p>
<p class="lab-a__s">Potential applications</p>
<ul class="lab-a__tags"><li>Intelligent game characters</li><li>Interactive mentors</li><li>Intelligent toys</li><li>Embodied AI</li><li>Personal assistants</li><li>Human performance</li></ul>
<p class="lab-a__go"><a href="mailto:{EMAIL}?subject=Intelligent%20Character%20Systems&amp;body=Name%20and%20organization%3A%0AWhat%20you%20have%20in%20mind%3A" data-event="lab_area_characters">Discuss this area <i aria-hidden="true">&rarr;</i></a></p></article>
<article id="spatial"><figure class="lab-a__fig"><img src="/img/lab/spatial-connected-plaza-800.webp" srcset="/img/lab/spatial-connected-plaza-800.webp 800w, /img/lab/spatial-connected-plaza-1200.webp 1200w" sizes="(max-width:1023px) 92vw, 30vw" width="800" height="450" alt="Visitors play together in a public plaza with a digital portal and interactive floor graphics." loading="lazy" decoding="async"/><figcaption>Concept study &middot; Shared play in physical spaces</figcaption></figure><h2>Spatial Computing &amp; Connected Experiences</h2>
<p class="lab-a__d">Exploring location-based gaming, XR and spatial computing, including mobile and wearable interfaces and interactive experiences, including experiential marketing, that bring digital entertainment into physical places.</p>
<p class="lab-a__s">Potential applications</p>
<ul class="lab-a__tags"><li>Smart glasses</li><li>Spatial AI</li><li>Connected play</li><li>Experiential marketing</li><li>IRL activations</li><li>Experiential entertainment</li></ul>
<p class="lab-a__go"><a href="mailto:{EMAIL}?subject=Spatial%20Computing%20and%20Connected%20Experiences&amp;body=Name%20and%20organization%3A%0AWhat%20you%20have%20in%20mind%3A" data-event="lab_area_spatial">Discuss this area <i aria-hidden="true">&rarr;</i></a></p></article>
</div></div></section>
'''
    ents = approved()[:3]
    if ents:
        s += f'<section class="lab-sec surf-dark" id="notes"><div class="wrap"><div class="lab-head"><p class="v2-kick v2-kick--dark">Lab Notes</p><h2>Latest updates.</h2></div>{notes(ents)}</div></section>\n'
    s += f'''<section class="lab-sec surf-light" id="collaborate"><div class="wrap lab-collab"><div><p class="v2-kick">Collaborate</p><h2>Interested in exploring something together?</h2></div>
<div class="lab-collab__act"><p>Some of this work may evolve into original properties, while other ideas are opportunities for creative or technical collaboration. If something here connects with what you&rsquo;re building, I&rsquo;d like to hear from you.</p>
<p class="lab-cta"><a class="btn btn--ink" href="mailto:{EMAIL}?subject=Lab%20collaboration&amp;body=Name%20and%20organization%3A%0AWhich%20area%20or%20project%3A%0AWhat%20you%20have%20in%20mind%3A" data-event="lab_inquiry_general">Discuss a collaboration</a>
<a class="btn btn--oink" href="/studio/" data-event="lab_to_studio">Explore the Studio</a></p></div></div></section>
</main>
''' + FOOT + TAIL
    write("lab/index.html", s)

def build_project(p):
    others = [q for q in D["projects"] if q["slug"] != p["slug"]]
    s = head(f'{p["name"]} | BlueSe7en Lab', p["meta"], f'/lab/{p["slug"]}/', og_for(p["slug"]))
    s += nav("lab") + '\n<main id="main">\n'
    tag = f'<p class="lab-phero__tag">{p["tagline"]}</p>' if p.get("tagline") else ""
    s += f'''<section class="lab-phero{" lab-phero--text" if not p.get("image") else ""}" style="{theme(p)}"><div class="wrap lab-phero__in"><div class="lab-phero__txt"><p class="lab-crumb"><a href="/lab/">The Lab</a></p>{status(p)}<h1>{p["name"]}</h1>{tag}<p class="lab-phero__desc">{p["premise"]}</p></div>{plate(p, "lab-plate--hero") if p.get("image") else ""}</div></section>
<section class="lab-body surf-dark"><div class="wrap lab-body__in"><div class="lab-block"><h2>About</h2><div class="lab-block__c"><p>{p["intro"]}</p>
<dl class="lab-rows">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["rows"])}</dl></div></div>'''
    if p.get("gallery"):
        figs = "".join(f'<figure><img src="{g["src"]}" width="{g["w"]}" height="{g["h"]}" alt="{html.escape(g["alt"])}" loading="lazy" decoding="async"/>' + (f'<figcaption>{g["caption"]}</figcaption>' if g.get("caption") else "") + "</figure>" for g in p["gallery"])
        s += f'<div class="lab-block"><h2>Visual development</h2><div class="lab-block__c lab-gallery">{figs}</div></div>'
    s += "</div></section>\n"
    ents = [e for e in approved() if e["project"] == p["slug"]]
    if ents:
        s += f'<section class="lab-sec surf-dark lab-sec--tight"><div class="wrap"><div class="lab-head"><h2>Lab Notes</h2></div>{notes(ents)}</div></section>\n'
    ctas = "".join(f'<a class="btn {"btn--sig" if c["kind"]=="primary" else "btn--line"}" href="{href(c["href"])}"{ext(href(c["href"]))} data-event="{c["event"]}">{c["label"]}</a>' for c in p["ctas"])
    s += f'<section class="lab-sec surf-dark lab-sec--cta"><div class="wrap"><p class="lab-cta">{ctas}</p></div></section>\n'
    s += '<section class="lab-sec surf-light lab-sec--tight"><div class="wrap"><p class="v2-kick">More from the Lab</p><ul class="lab-others">'
    for q in others:
        t = f'<em>{q["tagline"]}</em>' if q.get("tagline") else f'<em>{q["status"]}</em>'
        s += f'<li><a href="/lab/{q["slug"]}/" data-event="lab_other_{q["slug"].replace("-","_")}"><span>{q["name"]}</span>{t}</a></li>'
    s += '</ul><p><a class="lab-more lab-more--dark" href="/lab/">Back to the Lab &rarr;</a></p></div></section>\n</main>\n' + FOOT + TAIL
    write(f'lab/{p["slug"]}/index.html', s)

def build_stub(rel, target, title):
    write(rel, f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{title}</title><link rel="canonical" href="{SITE}{target}"/><meta http-equiv="refresh" content="0; url={target}"/><meta name="robots" content="noindex"/>
<script>location.replace("{target}");</script></head><body style="background:#080B12;color:#F2F0E9;font-family:sans-serif;padding:40px"><p>This page has moved to <a href="{target}" style="color:#00C9DE">{target}</a>.</p></body></html>
''')

if __name__ == "__main__":
    build_hub()
    for p in D["projects"]: build_project(p)
    build_stub("lab.html", "/lab/", "The Lab | BlueSe7en")
    # Retired from the public build (held privately): remove generated output if present
    import shutil
    for old in ("lab/rezdom", "lab/designing-marshall", "lab/journal", "lab/character-intelligence"):
        shutil.rmtree(os.path.join(ROOT, old), ignore_errors=True)
    for old in ("img/og-lab-rezdom.jpg", "img/og-lab-designing-marshall.jpg", "img/og-lab-character-intelligence.jpg"):
        try: os.remove(os.path.join(ROOT, old))
        except FileNotFoundError: pass
    print("built")
