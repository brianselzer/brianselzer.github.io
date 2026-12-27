#!/usr/bin/env python3
"""Generates /strategy/index.html, /studio/index.html and the advisory.html redirect stub. Run: python3 _lab/pages.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared import *   # noqa
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def write(rel, s):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(s)

def rows(items=(), dark=False):
    cls = ' style="color:var(--bone)"' if dark else ""
    out = f'<ol class="c-rows"{cls}>'
    for i, (h, p) in enumerate(items, 1):
        n = f'<span class="c-rows__n"{" style=color:var(--signal)" if dark else ""}>{i:02d}</span>'
        pc = ' style="color:var(--txt-light)"' if dark else ""
        out += f'<li>{n}<div><h3>{h}</h3><p{pc}>{p}</p></div></li>'
    return out + "</ol>"

def offer(kicker, name, who, problem, deliv, nxt, cta_label, cta_href, ev):
    d = "".join(f"<li>{x}</li>" for x in deliv)
    return f'''<section class="surf-dark c-sec st-offer" id="{ev}"><div class="wrap">
 <p class="v2-kick v2-kick--dark">{kicker}</p><h2>{name}</h2>
 <div class="st-offer__grid">
  <div><h3>Who it is for</h3><p>{who}</p><h3>The problem</h3><p>{problem}</p></div>
  <div><h3>What you could get</h3><ul class="st-list">{d}</ul></div>
  <div><h3>Next step</h3><p>{nxt}</p><p><a class="btn btn--sig" href="{cta_href}" data-event="{ev}_click">{cta_label}</a></p>
   <p class="st-fine">Scope and terms are agreed case by case.</p></div>
 </div></div></section>'''

# ---------- STRATEGY ----------
S_MAIL = mailto("Strategic challenge", ["Company:", "The decision or challenge:", "Timeline:"])
S_SPRINT = mailto("Product & Experience Innovation Sprint", ["Company:", "The product, platform or experience:", "Timeline:"])
S_HAI = mailto("Human-AI Performance Design Sprint", ["Company:", "The audience and capability you want to develop:", "Timeline:"])
S_RETAIN = mailto("Advisory or fractional leadership", ["Company:", "What you need help with:", "Timeline:"])
strategy = head("Strategy | Brian Selzer, BlueSe7en", "Product, platform and partnership strategy from Brian Selzer. Consulting, advisory and fractional strategic leadership for companies in games, entertainment, emerging technology and human-AI performance.", "/strategy/", "/img/og-strategy.jpg") + nav("strategy") + f'''
<main id="main" class="pg-strategy">
<section class="c-hero--type st-hero" data-parallax>{PLANES}<div class="wrap st-hero__grid">
 <div><p class="label c-hero__eyebrow"><span>&#9679;</span> Strategy</p>
 <h1>Find the opportunity in <span class="acc">what&rsquo;s next.</span></h1>
 <p class="c-hero__sub">I help companies in entertainment and technology see where the next commercial opportunity is, then decide what to build, who to build it with and how to take it to market.</p>
 <div class="c-hero__ctas"><a class="btn btn--sig" href="{S_MAIL}" data-event="strategy_hero_inquiry">Discuss a strategic challenge</a><a class="btn btn--line" href="/work.html" data-event="strategy_hero_work">See the work</a></div></div>
 <figure class="st-hero__art"><img src="/img/opportunity.svg" width="520" height="400" alt="Two overlapping circles, technology and audience, with the opportunity marked where they meet." decoding="async"/></figure>
</div></section>

<section class="surf-dark c-sec st-band"><div class="wrap c-split">
 <div class="c-split__title"><span class="label">Where I help</span><h2>Make the next move count.</h2></div>
 {rows(dark=True, items=[
  ("You are weighing a new product, platform or experience", "I size the opportunity, shape the concept and say plainly what it would take to build."),
  ("You own IP that should be working harder", "I map where a franchise, character or story can go next, and who should help take it there."),
  ("You need partners you do not have yet", "Licensing, alliances and business development, with introductions across games, entertainment and technology."),
  ("Your digital, physical and community pieces do not add up", "I use <a href=\"/playablesystems.html\" data-event=\"strategy_psd_click\">Playable Systems Design</a> to make them reinforce each other."),
  ("You need to turn AI capability into human value", "Define where intelligent characters, simulations and interactive learning can improve how people learn, work and collaborate with AI. <a href=\"#human-ai-sprint\" data-event=\"strategy_needs_hai_link\">See the Human-AI Performance Design Sprint</a>."),
 ])}
</div></section>

{offer("Start here", "Product &amp; Experience Innovation Sprint",
 "Companies evaluating a new product, technology, platform or experience.",
 "A promising idea with an unclear market, technology path or business case.",
 ["Opportunity assessment", "Product or experience concept", "Platform and technology recommendations", "Commercial feasibility considerations", "A recommended development roadmap"],
 "A short conversation to shape the scope.", "Discuss a sprint", S_SPRINT, "strategy_sprint")}

<section class="surf-dark c-sec st-hai" id="human-ai-sprint"><div class="wrap">
 <p class="v2-kick v2-kick--dark">Human-AI Performance</p><h2>Human-AI Performance Design Sprint</h2>
 <div class="st-hai__grid">
  <div><h3>Who it is for</h3><p>Organizations exploring AI adoption, workforce learning, customer education or skill development.</p>
   <h3>The problem</h3><p>The technology is available, but the target behavior, the experience and the evidence of value are not yet defined.</p></div>
  <div><h3>What you could get</h3><ul class="st-list"><li>Target audience and the capability or behavior objective</li><li>One mentor or scenario-based experience, mapped</li><li>Concept and prototype scope</li><li>A practical measurement plan</li><li>A recommended implementation roadmap</li></ul></div>
  <div><h3>Next step</h3><p>A short conversation to shape the scope.</p><p><a class="btn btn--sig" href="{S_HAI}" data-event="strategy_hai_sprint_click">Discuss a sprint</a></p>
   <p class="st-fine">Scope and fees are agreed case by case.</p></div>
 </div></div></section>

<section class="surf-dark c-sec st-band st-band--alt" id="applied-storytelling"><div class="wrap"><div class="v2-as">
  <div class="v2-as__lead"><p class="v2-kick v2-kick--dark">Specialist capability</p><h3>Applied Storytelling</h3><p class="v2-as__tag">Entertainment intelligence for human performance.</p></div>
  <div class="v2-as__body"><p>I bring the principles of gaming, interactive storytelling and emerging technology into industries where human engagement drives measurable outcomes. My focus is designing experiences that help people learn, develop skills, change behaviors and build lasting relationships with products, organizations and ideas.</p>
   <p><a class="v2-more" href="mailto:{EMAIL}?subject=Applied%20Storytelling%20inquiry&body=Company%3A%0AWhat%20you%20want%20people%20to%20learn%20or%20do%3A%0ATimeline%3A" data-event="applied_storytelling_click">Discuss Applied Storytelling &rarr;</a></p>
   <p class="st-practice">In practice, that can mean a character who coaches a learner through a realistic scenario, or a game-like system that makes a new skill easy to practice.</p></div>
</div></div></section>

<section class="surf-light c-sec st-eng" id="engage"><span id="leadership"></span><div class="wrap c-split">
 <div class="c-split__title"><span class="label">How we work together</span><h2>Engagements, scoped to the job.</h2></div>
 <div><ul class="st-ways">
  <li><b>Project consulting.</b> A defined question and a defined deliverable.</li>
  <li><b>Retained advisory.</b> A regular senior sounding board for decisions as they come up.</li>
  <li><b>Fractional strategic leadership.</b> Hands-on leadership inside a team or initiative for a set period.</li>
  <li><b>Partnerships.</b> Commercial and creative arrangements built around a shared goal.</li>
 </ul>
 <p class="st-note">I lead engagements personally and bring in trusted collaborators when a project needs them. Hands-on production work is on the <a href="/studio/" data-event="strategy_studio_link">Studio</a> page.</p>
 <p><a class="btn btn--ink" href="{S_RETAIN}" data-event="strategy_engage_inquiry">Discuss an engagement</a></p></div>
</div></section>

<section class="surf-dark c-sec st-rel"><div class="wrap">
 <h2 class="st-h2">Experience behind it.</h2>
 <ul class="st-rel__grid"><li><a href="/work.html#marvel" data-event="strategy_work_marvel"><span class="st-rel__img"><picture><source type="image/webp" srcset="/img/work-marvel.webp"/><img src="/img/work-marvel.jpg" width="808" height="576" alt="Marvel mobile games on a phone over comic pages" loading="lazy"/></picture></span><span class="st-rel__t">Marvel Mobile<small>Licensed IP at scale</small></span></a></li><li><a href="/work.html#ogmento" data-event="strategy_work_ogmento"><span class="st-rel__img"><picture><source type="image/webp" srcset="/img/work-nba.webp"/><img src="/img/work-nba.jpg" width="1024" height="500" alt="NBA King of the Court location-based AR game on a phone over a city street" loading="lazy"/></picture></span><span class="st-rel__t">Ogmento<small>Location-based AR</small></span></a></li><li><a href="/work.html#louvre" data-event="strategy_work_louvre"><span class="st-rel__img"><picture><source type="image/webp" srcset="/img/work-louvre.webp"/><img src="/img/work-louvre.jpg" width="800" height="450" alt="Visa Live at Le Louvre, a mixed-reality concert stream" loading="lazy"/></picture></span><span class="st-rel__t">Visa Live at Le Louvre<small>Mixed reality and Roblox</small></span></a></li></ul>
</div></section>

<section class="c-cta"><div class="wrap c-cta__in">
 <div><h2>What are you deciding?</h2><p class="v2-cta__sub">Tell me the challenge and the timeline.</p></div>
 <div class="c-cta__act"><a class="btn btn--ink" href="{S_MAIL}" data-event="strategy_close_inquiry">Discuss a strategic challenge</a>
  <p class="c-cta__alt"><a href="https://calendly.com/brian-selzer/30min" target="_blank" rel="noopener" data-event="strategy_close_book">Book a call</a> &middot; <a href="mailto:{EMAIL}" data-event="strategy_close_email">{EMAIL}</a></p></div>
</div></section>
</main>
''' + FOOT + TAIL
write("strategy/index.html", strategy)

# ---------- STUDIO ----------
T_MAIL = mailto("Creative project", ["Company:", "The project or property:", "Timeline:"])
T_SPRINT = mailto("IP & Worldbuilding Sprint", ["Company or creator:", "The property or idea:", "Timeline:"])
studio = head("Studio | Brian Selzer, BlueSe7en", "Creative development and executive production for entertainment IP, games and experiences, led by Brian Selzer.", "/studio/", "/img/og-studio.jpg") + nav("studio") + f'''
<main id="main" class="pg-studio">
<section class="c-hero--type st-hero st-hero--img" data-parallax>{PLANES}<div class="wrap st-hero__grid">
 <div><p class="label c-hero__eyebrow"><span>&#9679;</span> Studio</p>
 <h1>Bring new worlds <span class="acc">to life.</span></h1>
 <p class="c-hero__sub">Executive production and creative development for original worlds, licensed properties, intelligent characters and interactive experiences across physical and digital realities.</p>
 <div class="c-hero__ctas"><a class="btn btn--sig" href="{T_MAIL}" data-event="studio_hero_inquiry">Discuss a creative project</a><a class="btn btn--line" href="/work.html" data-event="studio_hero_work">See the work</a></div></div>
 <figure class="st-hero__art st-hero__photo"><picture><source type="image/webp" srcset="/img/work-louvre.webp"/><img src="/img/work-louvre.jpg" width="800" height="450" alt="Visa Live at Le Louvre, a mixed-reality concert streamed into Roblox" decoding="async"/></picture><figcaption>Visa Live at Le Louvre. Co-producer, EverGame Media.</figcaption></figure>
</div></section>

<section class="surf-dark c-sec st-band"><div class="wrap c-split">
 <div class="c-split__title"><span class="label">The Studio</span><h2>From idea to experience.</h2></div>
 <div><ul class="st-ways">
  <li><b>Executive production.</b> Senior leadership from concept through delivery.</li>
  <li><b>IP development.</b> Original properties and franchise expansion, with characters and narrative.</li>
  <li><b>Interactive experiences.</b> Concept, design direction and production oversight.</li>
  <li><b>Physical-digital experiences.</b> Entertainment that moves between screens, places and communities.</li>
  <li><b>Intelligent experiences.</b> Creative design and production of AI-driven characters, mentors and scenario-based experiences that serve a defined human objective.</li>
 </ul>
 <p class="st-note">Original IP is something I create. Licensed IP is something I produce or adapt for its rights holder, and I credit each that way. My own properties are in <a href="/lab/" data-event="studio_lab_link">the Lab</a>.</p></div>
</div></section>

<section class="surf-dark c-sec st-rel st-rel--early"><div class="wrap">
 <h2 class="st-h2">Related work.</h2>
 <ul class="st-rel__grid"><li><a href="/work.html#marvel" data-event="studio_work_marvel"><span class="st-rel__img"><picture><source type="image/webp" srcset="/img/work-marvel.webp"/><img src="/img/work-marvel.jpg" width="808" height="576" alt="Marvel mobile games on a phone over comic pages" loading="lazy"/></picture></span><span class="st-rel__t">Marvel Mobile<small>Licensed IP</small></span></a></li><li><a href="/work.html#louvre" data-event="studio_work_louvre"><span class="st-rel__img"><picture><source type="image/webp" srcset="/img/work-louvre.webp"/><img src="/img/work-louvre.jpg" width="800" height="450" alt="Visa Live at Le Louvre, a mixed-reality concert stream" loading="lazy"/></picture></span><span class="st-rel__t">Visa Live at Le Louvre<small>Co-producer, EverGame Media</small></span></a></li><li><a href="/work.html#claires" data-event="studio_work_claires"><span class="st-rel__img"><picture><source type="image/webp" srcset="/img/work-claires.webp"/><img src="/img/work-claires.jpg" width="1029" height="611" alt="Claire's experience in Roblox" loading="lazy"/></picture></span><span class="st-rel__t">Claire&rsquo;s<small>Interactive brand experience</small></span></a></li></ul>
</div></section>

{offer("Start here", "IP &amp; Worldbuilding Sprint",
 "Companies and creators with an IP idea, or an existing property that needs a clear creative direction.",
 "Strong raw material without a shared vision, audience plan or path to production.",
 ["Creative direction", "Narrative and character frameworks", "Audience strategy", "Potential format extensions", "A development plan"],
 "A short conversation to shape the scope.", "Discuss a sprint", T_SPRINT, "studio_sprint")}

<section class="surf-dark c-sec st-link"><div class="wrap st-link__in"><p>Much of this work draws on Applied Storytelling, my specialist capability for experiences that help people learn and perform.</p><a class="v2-more" href="/strategy/#applied-storytelling" data-event="studio_to_applied_storytelling">See the full capability on Strategy &rarr;</a></div></section>

<section class="c-cta"><div class="wrap c-cta__in">
 <div><h2>Have something worth building?</h2><p class="v2-cta__sub">Tell me about the property or project and where it stands.</p></div>
 <div class="c-cta__act"><a class="btn btn--ink" href="{T_MAIL}" data-event="studio_close_inquiry">Discuss a creative project</a>
  <p class="c-cta__alt"><a href="https://calendly.com/brian-selzer/30min" target="_blank" rel="noopener" data-event="studio_close_book">Book a call</a> &middot; <a href="mailto:{EMAIL}" data-event="studio_close_email">{EMAIL}</a></p></div>
</div></section>
</main>
''' + FOOT + TAIL
write("studio/index.html", studio)

# ---------- ADVISORY redirect stub ----------
write("advisory.html", f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"/><title>Strategy | Brian Selzer, BlueSe7en</title>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta http-equiv="refresh" content="0; url=/strategy/"/><link rel="canonical" href="{SITE}/strategy/"/><meta name="robots" content="noindex"/>
<script>location.replace('/strategy/'+location.hash)</script></head>
<body style="background:#080B12;color:#F2F0E9;font-family:sans-serif;padding:40px"><p>This page has moved. <a href="/strategy/" style="color:#00C9DE">Go to Strategy</a>.</p></body></html>
''')
print("pages built")
