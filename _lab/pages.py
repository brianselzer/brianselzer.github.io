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
strategy = head("Strategy | Brian Selzer, BlueSe7en", "Product and commercial strategy, business development and fractional leadership from Brian Selzer for entertainment, technology and brand teams.", "/strategy/", "/img/og-strategy.jpg") + nav("strategy") + f'''
<main id="main" class="pg-strategy">
<section class="c-hero--type st-hero" data-parallax>{PLANES}<div class="wrap st-hero__grid">
 <div><p class="label c-hero__eyebrow"><span>&#9679;</span> Strategy</p>
 <h1>Find the opportunity in <span class="acc">what&rsquo;s next.</span></h1>
 <p class="c-hero__sub">I help entertainment companies, brands and technology businesses identify new commercial opportunities, navigate emerging technologies and bring the right products and experiences to market.</p>
 <div class="c-hero__ctas"><a class="btn btn--sig" href="{S_MAIL}" data-event="strategy_hero_inquiry">Discuss a strategic challenge</a><a class="btn btn--line" href="/work.html" data-event="strategy_hero_work">See the work</a></div></div>
 <figure class="st-hero__art"><img src="/img/opportunity.svg" width="520" height="400" alt="Two overlapping circles, technology and audience, with the opportunity marked where they meet." decoding="async"/></figure>
</div></section>

<section class="surf-dark c-sec st-band st-band--tight"><div class="wrap c-split">
 <div class="c-split__title"><span class="label">Where I help</span><h2>Make the next move count.</h2></div>
 <div><ul class="st-ways st-ways--needs">
  <li><b>You are weighing a new product, platform or experience.</b> I shape the product and commercial strategy, including monetization and go-to-market, and say plainly what it would take to build.</li>
  <li><b>You own IP that should be working harder.</b> I map where it can go next, structure the licensing and partnerships that take it there, and set clear guardrails for AI, rights and brand integrity.</li>
  <li><b>You need partners you do not have yet.</b> Business development and strategic partnerships across games, entertainment and technology.</li>
  <li><b>Your digital, physical and community pieces do not add up.</b> I use <a href="/playablesystems.html" data-event="strategy_psd_click">Playable Systems Design</a> to make them reinforce each other.</li>
  <li><b>You need to turn AI capability into human value.</b> I define where intelligent characters, simulations and interactive learning can improve how people learn, work and perform. <a href="#human-ai-sprint" data-event="strategy_needs_hai_link">See the Human-AI Performance Design Sprint</a>.</li>
 </ul>
 <p class="st-note">The work spans XR, AI and other emerging platforms, and my industry relationships across games, entertainment and technology are a supporting strength I use where they help.</p></div>
</div></section>

<section class="surf-light c-sec st-eng" id="engage"><span id="leadership"></span><div class="wrap">
 <div class="st-eng__head"><p class="v2-kick">How we work together</p><h2>Senior leadership, scoped to the job.</h2></div>
 <div class="st-eng__lead">
  <article><h3>Retained advisory</h3><p>A regular senior sounding board for the decisions that keep arriving: product direction, partnerships, platform bets and creative calls. You get a standing relationship and a fast answer.</p></article>
  <article><h3>Fractional strategic leadership</h3><p>Hands-on leadership inside your team or initiative for a set period. I run the work, set the direction and bring in trusted collaborators when it needs them.</p></article>
 </div>
 <ul class="st-eng__more"><li><b>Project consulting.</b> A defined question and a defined deliverable.</li><li><b>Partnerships.</b> Commercial and creative arrangements built around a shared goal.</li></ul>
 <p class="st-eng__act"><a class="btn btn--ink" href="{S_RETAIN}" data-event="strategy_engage_inquiry">Discuss an engagement</a> <span class="st-note">Scope and fees are agreed case by case. Hands-on production work is on the <a href="/studio/" data-event="strategy_studio_link">Studio</a> page.</span></p>
</div></section>

<section class="surf-dark c-sec st-sprints"><div class="wrap">
 <p class="v2-kick v2-kick--dark">Focused engagements</p><h2>A useful place to start.</h2>
 <p class="st-sprints__intro">A sprint is one way to begin. I also work on defined projects, ongoing advisory engagements and embedded leadership assignments.</p>
 <div class="st-sprints__grid">
  <article id="strategy_sprint"><h3>Product &amp; Experience Innovation Sprint</h3>
   <p><b>For</b> companies evaluating a new product, technology, platform or experience.</p>
   <p><b>The problem</b> A promising idea with an unclear market, technology path or business case.</p>
   <ul class="st-list"><li>Opportunity assessment</li><li>Product or experience concept</li><li>Platform and technology recommendations</li><li>Commercial feasibility considerations</li><li>A recommended development roadmap</li></ul>
   <p><a class="btn btn--sig" href="{S_SPRINT}" data-event="strategy_sprint_click">Discuss a sprint</a></p></article>
  <article id="human-ai-sprint"><h3>Human-AI Performance Design Sprint</h3>
   <p><b>For</b> organizations exploring AI adoption, workforce learning, customer education or skill development.</p>
   <p><b>The problem</b> The technology is available, but the target behavior, the experience and the evidence of value are not yet defined.</p>
   <ul class="st-list"><li>Target audience and the capability or behavior objective</li><li>One mentor or scenario-based experience, mapped</li><li>Concept and prototype scope</li><li>A practical measurement plan</li><li>A recommended implementation roadmap</li></ul>
   <p><a class="btn btn--sig" href="{S_HAI}" data-event="strategy_hai_sprint_click">Discuss a sprint</a></p></article>
 </div>
 <p class="st-fine">Scope and fees are agreed case by case. Neither sprint is required to work with me.</p>
</div></section>

<section class="surf-dark c-sec st-band st-band--alt" id="applied-storytelling"><div class="wrap"><div class="v2-as">
  <div class="v2-as__lead"><p class="v2-kick v2-kick--dark">Specialist capability</p><h3>Applied Storytelling</h3><p class="v2-as__tag">Entertainment intelligence for human performance.</p></div>
  <div class="v2-as__body"><p>I bring the principles of gaming, interactive storytelling and emerging technology into industries where human engagement drives measurable outcomes. My focus is designing experiences that help people learn, develop skills, change behaviors and build lasting relationships with products, organizations and ideas.</p>
   <p><a class="v2-more" href="mailto:{EMAIL}?subject=Applied%20Storytelling%20inquiry&body=Company%3A%0AWhat%20you%20want%20people%20to%20learn%20or%20do%3A%0ATimeline%3A" data-event="applied_storytelling_click">Discuss Applied Storytelling &rarr;</a></p>
   <p class="st-practice">In practice, that can mean a character who coaches a learner through a realistic scenario, or a game-like system that makes a new skill easy to practice.</p></div>
</div></div></section>

<section class="surf-dark c-sec st-rel st-rel--slim"><div class="wrap">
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
studio = head("Studio | Brian Selzer, BlueSe7en", "BlueSe7en is an independent creative and production studio led by Brian Selzer, developing games, entertainment properties and interactive experiences.", "/studio/", "/img/og-studio.jpg") + nav("studio") + f'''
<main id="main" class="pg-studio">
<section class="c-hero--type st-hero st-hero--img" data-parallax>{PLANES}<div class="wrap st-hero__grid">
 <div><p class="label c-hero__eyebrow"><span>&#9679;</span> Studio</p>
 <h1>Bring new worlds <span class="acc">to life.</span></h1>
 <p class="c-hero__sub">BlueSe7en is an independent creative and production studio led by Brian Selzer. We develop games, original and licensed entertainment properties, and interactive experiences for brands and emerging platforms.</p>
 <div class="c-hero__ctas"><a class="btn btn--sig" href="{T_MAIL}" data-event="studio_hero_inquiry">Discuss a creative project</a><a class="btn btn--line" href="/work.html" data-event="studio_hero_work">See the work</a></div></div>
 <figure class="st-hero__art st-hero__photo"><picture><source type="image/webp" srcset="/img/work-louvre.webp"/><img src="/img/work-louvre.jpg" width="800" height="450" alt="Visa Live at Le Louvre, a mixed-reality concert streamed into Roblox" decoding="async"/></picture><figcaption>Visa Live at Le Louvre. Co-producer, EverGame Media.</figcaption><p class="st-award">2024 w3 Awards, Best in Show, Emerging Tech, Creative Innovation: Metaverse or World-building Design, awarded to EverGame Media for Visa Live at Le Louvre. <a href="https://www.w3award.com/2025/04/winner-story-visa-live-at-le-louvre-by-evergame-media/" target="_blank" rel="noopener" data-event="studio_award_source">Winner story</a></p></figure>
</div></section>

<section class="surf-dark c-sec st-band st-model"><div class="wrap c-split">
 <div class="c-split__title"><span class="label">The Studio</span><h2>From idea to experience.</h2>
  <p class="st-model__intro">BlueSe7en is built around a flexible production model. Drawing on an international network of experienced artists, developers, designers and production partners, we bring the right expertise to each project.</p>
  <p class="st-model__intro st-model__intro--2">With direct executive leadership from concept through delivery, we combine established production disciplines with modern tools and workflows to move efficiently, manage complexity and maintain creative quality.</p>
  <figure class="st-model__fig"><img src="/img/opmodel.svg" width="480" height="340" alt="Operating model: executive production leadership at the centre, connected to creative development, technical development, production partners and the client team." loading="lazy" decoding="async"/></figure></div>
 <div><ul class="st-ways">
  <li><b>Executive production.</b> Senior project leadership from concept through delivery, including team assembly, development oversight and production accountability.</li>
  <li><b>IP development and worldbuilding.</b> Original properties, character development, franchise expansion and new interactive expressions of licensed IP.</li>
  <li><b>Games and interactive entertainment.</b> Creative development and executive production of commercial games for brands and entertainment properties, from web and mobile games to virtual worlds and connected play.</li>
  <li><b>XR, spatial and experiential production.</b> Creative development and production across AR, VR, mixed reality, wearable interfaces, location-based experiences and interactive brand activations.</li>
  <li><b>Intelligent experiences.</b> Design and development of AI-powered characters, contextual intelligence and interactive experiences that support entertainment, learning and human performance.</li>
 </ul>
 <p class="st-invite">Whether you&rsquo;re starting with an idea or already have a project in development, BlueSe7en can take on a defined production scope or work alongside your existing team. I lead the engagement personally, bringing in trusted creative and technical partners as the project requires.</p>
 <p><a class="btn btn--sig" href="{T_MAIL}" data-event="studio_invite_inquiry">Discuss a creative project</a></p>
 <p class="st-note">We develop original properties and work with rights holders to bring established IP into new formats. BlueSe7en&rsquo;s independent creative explorations live in <a href="/lab/" data-event="studio_lab_link">the Lab</a>.</p></div>
</div></section>

<section class="surf-light c-sec st-people" id="human-led"><div class="wrap c-split">
 <div class="c-split__title"><span class="label">How we work</span><h2>Start and end with humans.</h2><p class="st-people__line">Build intelligently in between.</p></div>
 <div class="st-people__body"><p>Every project begins with an understanding of the people we&rsquo;re creating for. AI is expanding the possibilities of creative production, giving experienced teams new ways to explore ideas, accelerate development and deliver greater value.</p>
 <p>At BlueSe7en, we design production workflows around the opportunity, integrating AI where it advances the work and maintaining human creative direction throughout.</p>
 <p>We work alongside our clients&rsquo; creative, technical and legal teams to establish clear guidelines for intellectual property, brand integrity, approved tools and production standards.</p>
 <p class="st-people__principle">Better experiences for people. Built with intelligence and purpose.</p></div>
</div></section>

<section class="surf-dark c-sec st-rel st-rel--early"><div class="wrap">
 <h2 class="st-h2">Experience behind the work.</h2>
 <p class="st-rel__lead">Selected projects from my career, including work developed with established studios and production partners.</p>
 <ul class="st-rel__grid"><li><a href="/work.html#marvel" data-event="studio_work_marvel"><span class="st-rel__img"><picture><source type="image/webp" srcset="/img/work-marvel.webp"/><img src="/img/work-marvel.jpg" width="808" height="576" alt="Marvel mobile games on a phone over comic pages" loading="lazy"/></picture></span><span class="st-rel__t">Marvel Mobile<small>Licensed IP</small></span><span class="st-rel__r">Senior Director, Marvel Mobile, at MFORMA / Hands-On Mobile, a Marvel licensee</span></a></li><li><a href="/work.html#claires" data-event="studio_work_claires"><span class="st-rel__img"><picture><source type="image/webp" srcset="/img/work-claires.webp"/><img src="/img/work-claires.jpg" width="1029" height="611" alt="Claire's experience in Roblox" loading="lazy"/></picture></span><span class="st-rel__t">Claire&rsquo;s<small>Interactive brand experience</small></span><span class="st-rel__r">Creative and production development, through EverGame Media</span></a></li><li><a href="/work.html#ogmento" data-event="studio_work_ogmento"><span class="st-rel__img"><picture><source type="image/webp" srcset="/img/work-nba.webp"/><img src="/img/work-nba.jpg" width="1024" height="500" alt="NBA King of the Court location-based AR game on a phone over a city street" loading="lazy"/></picture></span><span class="st-rel__t">Ogmento<small>Location-based AR</small></span><span class="st-rel__r">Co-founder and President</span></a></li></ul>
</div></section>

{offer("One possible starting point", "IP &amp; Worldbuilding Sprint",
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
