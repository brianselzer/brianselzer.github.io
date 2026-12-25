"""Shared header, footer and head for generated pages (Lab, Strategy, Studio) and for syncing the nav on hand-written pages."""
import html
SITE = "https://brianselzer.com"
EMAIL = "brian@brianselzer.com"

def mailto(subject, body_lines):
    from urllib.parse import quote
    return f"mailto:{EMAIL}?subject={quote(subject)}&body={quote(chr(10).join(body_lines))}"

LINKS = [("Strategy", "/strategy/", "strategy"), ("Studio", "/studio/", "studio"), ("Work", "/work.html", "work"),
         ("The Lab", "/lab/", "lab"), ("Insights", "/insights.html", "insights"), ("About", "/index.html#about", "about")]

def nav_links(cur=None):
    out = []
    for label, href, key in LINKS:
        cur_attr = ' aria-current="page"' if key == cur else ""
        out.append(f'<a href="{href}"{cur_attr}>{label}</a>')
    return "".join(out)

def nav(cur=None):
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap nav__in">
 <a class="brand" href="/" aria-label="Brian Selzer, BlueSe7en, home"><img class="brand__logo" src="/logo.svg" width="179" height="44" alt="Brian Selzer, BlueSe7en"/></a>
 <nav class="nav__links" id="menu" aria-label="Primary">
  {nav_links(cur)}
 </nav>
 <a class="nav__cta" href="/contact.html" data-event="nav_lets_talk_click">Let&rsquo;s Talk</a>
 <button class="nav__toggle" aria-expanded="false" aria-controls="menu" aria-label="Menu">&#9776;</button>
</div></header>'''

FOOT = '''<footer><div class="wrap"><span>&copy; 2026 Brian Selzer &middot; BlueSe7en &middot; Los Angeles</span><span><a href="/strategy/">Strategy</a><a href="/studio/">Studio</a><a href="/work.html">Work</a><a href="/lab/">The Lab</a><a href="/insights.html">Insights</a><a href="/index.html#about">About</a><a href="/strategy/#leadership">Executive &amp; Fractional Leadership</a><a href="/playablesystems.html">Playable Systems</a><a href="/contact.html">Let&rsquo;s Talk</a></span></div></footer>'''

def head(title, desc, path, og="/img/og-bluese7en.jpg", extra_css=("/lab.css",), noindex=False):
    url = f"{SITE}{path}"
    css = "".join(f'<link rel="stylesheet" href="{c}"/>' for c in ("/tokens.css", "/home.css", "/v2.css") + tuple(extra_css))
    robots = '<meta name="robots" content="noindex"/>' if noindex else ""
    return f'''<!doctype html>
<html lang="en" data-type="A">
<head>
<meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}"/>
<meta name="theme-color" content="#080B12"/>{robots}
<link rel="canonical" href="{url}"/>
<link rel="icon" href="/favicon.svg" type="image/svg+xml"/>
<meta property="og:type" content="website"/><meta property="og:url" content="{url}"/>
<meta property="og:title" content="{html.escape(title)}"/><meta property="og:description" content="{html.escape(desc)}"/>
<meta property="og:image" content="{SITE}{og}"/><meta property="og:image:width" content="1200"/><meta property="og:image:height" content="630"/>
<meta name="twitter:card" content="summary_large_image"/>
<link rel="preload" href="/fonts/inter-tight-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin/>
{css}
</head>
<body>
'''

TAIL = '\n<script src="/home.js" defer></script>\n</body></html>\n'

PLANES = '<div class="c-planes" aria-hidden="true"><svg viewBox="0 0 600 560" aria-hidden="true" focusable="false"><g class="c-plane" data-d="6"><path d="M300 40 560 170 300 300 40 170Z" fill="rgba(8,11,18,.55)" stroke="#00C9DE" stroke-width="1.5"/></g><g class="c-plane" data-d="14"><path d="M300 150 560 280 300 410 40 280Z" fill="rgba(8,11,18,.55)" stroke="#F2F0E9" stroke-opacity=".5" stroke-width="1.5"/></g><g class="c-plane" data-d="24"><path d="M300 260 560 390 300 520 40 390Z" fill="rgba(8,11,18,.55)" stroke="#F2F0E9" stroke-opacity=".3" stroke-width="1.5"/></g><g class="c-plane" data-d="10"><circle cx="300" cy="170" r="9" fill="#FF674D"/><circle cx="300" cy="170" r="22" fill="none" stroke="#FF674D" stroke-opacity=".5"/></g></svg></div>'
