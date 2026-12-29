"""Standalone pages: /about/ and /insights/speaking/. Run: python3 _lab/extras.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from shared import head, nav, FOOT, TAIL, PLANES, mailto
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TOPICS = [
 ("Making the World Playable", "How gaming principles are transforming products, places and businesses."),
 ("Worldbuilding in the Age of AI", "The future of characters, entertainment IP and interactive storytelling."),
 ("Applied Storytelling", "Entertainment intelligence for learning and human performance."),
 ("Beyond the Screen", "Spatial computing and the convergence of physical and digital experiences."),
 ("Designing for Participation", "Building experiences that earn attention, engagement and loyalty."),
]
RECENT = [  # reverse chronological
 ("Resonant Systems: Designing Human-Centered Spatial Intelligence", "Panel", "AWE USA 2025", "June 12, 2025", "https://www.awexr.com/usa-2025/agenda/1303-panel-resonant-systems-designing-human-centered-sp"),
 ("Navigating the Fusion of Physical and Digital Marketing", "Panel", "AWE USA 2024", "June 19, 2024", "https://www.awexr.com/usa-2024/agenda/824-panel-navigating-the-fusion-of-physical-and-digita"),
]
MAJOR = ["CES", "SXSW", "San Diego Comic-Con", "Augmented World Expo", "GamesBeat", "Gartner Symposium ITxpo"]
PAST = ["3D Gaming Summit", "Augmented World Expo", "C3 Vision Lab (State of the Arts Event)", "CES", "Connected Health Conference", "CTIA (Enterprise Applications)",
 "Digital Hollywood", "Digital Out of Home Entertainment Event", "Emerging Communications Conference (eComm)", "GamesBeat", "GameNext LA", "Gartner Symposium ITxpo",
 "Hatch", "International Digital Senses Conference & Expo", "Mindshare", "NeuroGaming Conference", "Sandbox Summit", "San Diego Comic-Con", "Social Media Week LA",
 "Silicon Beach Festival", "SXSW", "TransVergence Summit", "Trimble Dimensions Conference", "Wearable Tech Expo", "XTech Expo"]

def esc(t): return t.replace("&", "&amp;")

MILES = [
 ("Original IP", "Characters, comics and stories", "I started in entertainment, creating original characters, comics and stories as the internet opened new ways to share them. Character and narrative have been the thread through everything since."),
 ("Mobile games", "Marvel Mobile", "Senior Director, Marvel Mobile, at MFORMA and Hands-On Mobile. I ran the Marvel mobile games business and licensing relationship across more than 25 titles, including Spider-Man and X-Men."),
 ("Location-based AR", "Ogmento", "Co-founder and President of Ogmento, an early venture-backed AR games company, founded in 2009. Our location-based titles included NBA King of the Court and Halo: King of the Hill. The company later became Flyby Media, which Apple acquired in 2016."),
 ("Community", "Augmented Reality Los Angeles", "Founded ARLA, a meetup that brought the city&rsquo;s AR developers, artists and companies into one room."),
 ("Enterprise spatial computing", "DAQRI", "Vice President of Business and Product Development at DAQRI, an enterprise AR company."),
 ("Intelligent wearables", "Neurable", "Vice President of Strategic Partnerships at Neurable, a neurotechnology company building brain-computer interfaces for wearables."),
 ("Branded entertainment", "EverGame Media", "Co-producer and creative partner on immersive brand experiences, including Visa Live at Le Louvre, Olympic World on Roblox and Claire&rsquo;s in Roblox."),
 ("Now", "BlueSe7en", "Strategy and production for games, spatial computing and human-AI experiences."),
]
PUBS = ["The Wall Street Journal", "Forbes", "Wired", "USA Today", "Los Angeles Times", "TechCrunch"]
PRESS = [
 (None, "Mad Men of Mobile", "Danielle Newnham &middot; Book &middot; Chapter-length profile", ""),
 (None, "Ctrl Alt Compete", "Documentary &middot; Featured appearance", ""),
 ("https://www.w3award.com/2025/04/winner-story-visa-live-at-le-louvre-by-evergame-media/", "Visa Live at Le Louvre by EverGame Media", "w3 Awards, 2024 Best in Show &middot; Company recognition", "press_w3"),
 ("https://techcrunch.com/2010/05/26/ogmento-first-ar-gaming-startup-to-win-vc-funding/", "Ogmento First AR Gaming Startup To Win VC Funding", "TechCrunch, 2010 &middot; Company coverage", "press_techcrunch"),
 ("https://www.ugotrade.com/2009/08/30/games-goggles-and-going-hollywood-how-ar-is-changing-the-entertainment-landscape-talking-with-brian-selzer-ogmento/", "Games, Goggles, and Going Hollywood: Talking with Brian Selzer, Ogmento", "UgoTrade, 2009 &middot; Interview", "press_ugotrade"),
 ("https://www.pocketgamer.biz/ogmento-ceo-brian-selzer-on-the-power-of-combining-ar-with-location-based-gaming/", "Interview on combining AR with location-based gaming", "PocketGamer.biz &middot; Interview", "press_pocketgamer_1"),
]

def about():
    s = head("About Brian Selzer | BlueSe7en", "Brian Selzer's career from original characters and Marvel Mobile to location-based AR, enterprise spatial computing and intelligent wearables, with selected press and recognition.", "/about/", og="/img/og-bluese7en.jpg")
    s += nav("about") + '\n<main id="main">\n'
    s += f'''<section class="c-hero--type st-hero" data-parallax>{PLANES}<div class="wrap">
 <p class="label c-hero__eyebrow"><span>&#9679;</span> About</p>
 <h1>About <span class="acc">Brian.</span></h1>
 <p class="c-hero__sub">I&rsquo;ve always been drawn to what&rsquo;s possible when worlds collide.</p>
 <div class="c-hero__ctas"><a class="btn btn--sig" href="/contact.html" data-event="about_hero_lets_talk">Let&rsquo;s Talk</a><a class="btn btn--line" href="#milestones" data-event="about_hero_milestones">Career milestones</a></div>
</div></section>
<section class="surf-light c-sec v2-aboutpg" id="story"><div class="wrap c-about">
 <picture><source type="image/webp" srcset="/img/brian-about-640.webp 640w, /img/brian-about-816.webp 816w" sizes="(max-width:1023px) 100vw, 460px"/><img src="/img/brian-about-816.jpg" srcset="/img/brian-about-640.jpg 640w, /img/brian-about-816.jpg 816w" sizes="(max-width:1023px) 100vw, 460px" width="816" height="1020" alt="Brian Selzer seated in a leather chair" loading="lazy"/></picture>
 <div>
 <p>I started in entertainment, creating characters and stories as the internet opened new ways to share them. That curiosity took me from original IP and comics to licensed mobile games for Marvel, then to augmented reality, where the physical world became a canvas for play.</p>
 <p>I like arriving before a technology&rsquo;s possibilities are fully understood, and working out what people can do with it and what businesses can grow around it. That is where digital realities, physical places and human experience meet, and it is where I work.</p>
 <p>Through BlueSe7en, I lead strategy and production engagements, and I keep building and experimenting myself, including working prototypes that let clients test an idea before committing to production. Some of what I am inventing for myself lives in <a href="/lab/" data-event="about_lab_click">the Lab</a>.</p>
 </div>
</div>
<div class="wrap v2-miles" id="milestones">
 <h2 class="v2-miles__h">Career milestones</h2>
 <p class="v2-miles__intro">The through-line is arriving early, from original characters and mobile games to location-based AR, enterprise spatial computing and intelligent wearables, and now the creative technology of today.</p>
 <ol class="v2-miles__list">{"".join(f'<li><span class="v2-miles__k">{k}</span><div><b>{t}</b><p>{d}</p></div></li>' for k,t,d in MILES)}</ol>
</div>
<div class="wrap v2-press" id="press">
 <h2 class="v2-miles__h">Press &amp; recognition</h2>
 <p class="v2-press__intro">Featured and quoted in major publications, with a few pieces to read.</p>
 <ul class="v2-press__pubs" aria-label="Publications that have featured or quoted me">{"".join(f'<li>{n}</li>' for n in PUBS)}</ul>
 <ul class="v2-press__list">{"".join(f'<li>{("<a href=" + chr(34) + u + chr(34) + " target=" + chr(34) + "_blank" + chr(34) + " rel=" + chr(34) + "noopener" + chr(34) + " data-event=" + chr(34) + ev + chr(34) + ">" + t + "</a>") if u else "<b>" + t + "</b>"}<span>{m}</span></li>' for u,t,m,ev in PRESS)}</ul>
 <p class="v2-press__more">I have also spoken at events around the world. <a href="/insights/speaking/" data-event="about_speaking_click">See speaking history &rarr;</a></p>
</div>
</section>
<section class="c-cta" id="contact"><div class="wrap c-cta__in">
 <div><h2>If you&rsquo;re building something interesting, I&rsquo;d love to hear about it.</h2></div>
 <div class="c-cta__act"><a class="btn btn--ink" href="/contact.html" data-event="about_close_lets_talk">Let&rsquo;s Talk</a>
  <p class="c-cta__quiet"><a href="/work.html" data-event="about_close_work">See selected work</a> &middot; <a href="/insights/speaking/" data-event="about_close_speaking">Speaking</a></p></div>
</div></section>
</main>
''' + FOOT + TAIL
    path = os.path.join(ROOT, "about/index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(s)

def speaking():
    invite = mailto("Speaking or workshop inquiry", ["Event or company:", "Date and location:", "Audience:", "Topic of interest:"])
    s = head("Speaking & Workshops | Brian Selzer", "Brian Selzer speaks and runs workshops on games, AI and spatial computing. Current topics, recent sessions, past events and how to invite him.", "/insights/speaking/")
    s += nav("insights") + '\n<main id="main">\n'
    s += f'''<section class="c-hero--type st-hero" data-parallax>{PLANES}<div class="wrap">
 <p class="label c-hero__eyebrow"><span>&#9679;</span> <a href="/insights.html" style="color:inherit">Insights</a> &middot; Speaking</p>
 <h1>Speaking &amp; <span class="acc">workshops.</span></h1>
 <p class="c-hero__sub">Keynotes, panels and team workshops on games, AI and the places where digital and physical life meet.</p>
 <div class="c-hero__ctas"><a class="btn btn--sig" href="{invite}" data-event="speaking_hero_invite">Invite me to speak</a><a class="btn btn--line" href="#past" data-event="speaking_hero_past">Past events</a></div>
</div></section>
<section class="surf-light c-sec spk-topics" id="topics"><div class="wrap c-split">
 <div class="c-split__title"><h2>Topics &amp; themes.</h2>
  <figure class="spk-photo"><picture><source media="(max-width:1023px)" type="image/webp" srcset="/img/speaking-wide-800.webp 800w, /img/speaking-wide-1200.webp 1200w" sizes="100vw"/><source type="image/webp" srcset="/img/speaking-portrait-640.webp 640w, /img/speaking-portrait-820.webp 820w" sizes="(min-width:1024px) 400px"/><img src="/img/speaking-portrait-820.jpg" width="820" height="1025" alt="Brian Selzer speaking on stage, gesturing as he presents to an audience." loading="lazy" decoding="async"/></picture></figure></div>
 <ol class="c-rows">{"".join(f'<li><span class="c-rows__n">{i+1:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i,(t,d) in enumerate(TOPICS))}</ol>
</div></section>
<!-- ASSET NEEDED: an authentic, cleared photograph of Brian speaking (not watermarked stock). When approved, add it to the hero or beside this list. Until then the layout stays text-only. -->
<section class="c-sec surf-dark" id="recent"><div class="wrap">
 <p class="v2-kick v2-kick--dark">Recent sessions</p><h2 class="st-h2">Selected recent engagements.</h2>
 <ul class="spk-recent">{"".join(f'<li><a href="{u}" target="_blank" rel="noopener" data-event="speaking_recent_{i+1}"><span class="spk-recent__k">{ev} &middot; {fmt}</span><span class="spk-recent__t">{t}</span><span class="spk-recent__d">{d} &middot; Session page on awexr.com &rarr;</span></a></li>' for i,(t,fmt,ev,d,u) in enumerate(RECENT))}</ul>
</div></section>
<section class="surf-light c-sec" id="past"><div class="wrap">
 <p class="v2-kick">Past engagements</p><h2 class="st-h2">Events where I have spoken.</h2>
 <ul class="spk-major">{"".join(f"<li>{esc(n)}</li>" for n in MAJOR)}</ul>
 <details class="spk-hist" id="history"><summary><span>Full speaking history</span><span class="spk-hist__n">{len(PAST)} events</span></summary>
 <ul class="spk-past">{"".join(f"<li>{esc(n)}</li>" for n in sorted(PAST, key=str.lower))}</ul></details>
 <script>(function(){{var d=document.getElementById("history");if(d&&window.matchMedia("(min-width:768px)").matches){{d.open=true;d.querySelector("summary").setAttribute("tabindex","-1");}}}})();</script>
</div></section>
<section class="c-cta" id="invite"><div class="wrap c-cta__in">
 <div><h2>Organizing an event or a team workshop?</h2><p class="v2-cta__sub">Let&rsquo;s discuss your audience and the experience you want to create.</p></div>
 <div class="c-cta__act"><a class="btn btn--ink" href="{invite}" data-event="speaking_close_invite">Invite me to speak</a>
  <p class="c-cta__quiet"><a href="/contact.html" data-event="speaking_close_lets_talk">Let&rsquo;s Talk</a> &middot; <a href="/insights.html" data-event="speaking_close_insights">Back to Insights</a></p></div>
</div></section>
</main>
''' + FOOT + TAIL
    path = os.path.join(ROOT, "insights/speaking/index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(s)

if __name__ == "__main__":
    about(); speaking(); print("extras built")
