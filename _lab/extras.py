"""Standalone pages nested under Insights: /insights/speaking/. Run: python3 _lab/extras.py"""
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
RECENT = [
 ("Navigating the Fusion of Physical and Digital Marketing", "Panel", "AWE USA 2024", "June 19, 2024", "https://www.awexr.com/usa-2024/agenda/824-panel-navigating-the-fusion-of-physical-and-digita"),
 ("Resonant Systems: Designing Human-Centered Spatial Intelligence", "Panel", "AWE USA 2025", "June 12, 2025", "https://www.awexr.com/usa-2025/agenda/1303-panel-resonant-systems-designing-human-centered-sp"),
]
PAST = ["3D Gaming Summit", "Augmented World Expo", "C3 Vision Lab (State of the Arts Event)", "CES", "Connected Health Conference", "CTIA (Enterprise Applications)",
 "Digital Hollywood", "Digital Out of Home Entertainment Event", "Emerging Communications Conference (eComm)", "GamesBeat", "GameNext LA", "Gartner Symposium ITxpo",
 "Hatch", "International Digital Senses Conference & Expo", "Mindshare", "NeuroGaming Conference", "Sandbox Summit", "San Diego Comic-Con", "Social Media Week LA",
 "Silicon Beach Festival", "SXSW", "TransVergence Summit", "Trimble Dimensions Conference", "Wearable Tech Expo", "XTech Expo"]

def esc(t): return t.replace("&", "&amp;")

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
<section class="surf-light c-sec" id="topics"><div class="wrap c-split">
 <div class="c-split__title"><span class="label">Topics</span><h2>What I speak about.</h2></div>
 <ol class="c-rows">{"".join(f'<li><span class="c-rows__n">{i+1:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i,(t,d) in enumerate(TOPICS))}</ol>
</div></section>
<section class="c-sec surf-dark" id="recent"><div class="wrap">
 <p class="v2-kick v2-kick--dark">Recent sessions</p><h2 class="st-h2">At AWE.</h2>
 <ul class="spk-recent">{"".join(f'<li><a href="{u}" target="_blank" rel="noopener" data-event="speaking_recent_{i+1}"><span class="spk-recent__k">{ev} &middot; {fmt}</span><span class="spk-recent__t">{t}</span><span class="spk-recent__d">{d} &middot; Session page on awexr.com &rarr;</span></a></li>' for i,(t,fmt,ev,d,u) in enumerate(RECENT))}</ul>
</div></section>
<section class="surf-light c-sec" id="past"><div class="wrap">
 <p class="v2-kick">Past engagements</p><h2 class="st-h2">Events where I have spoken.</h2>
 <p class="spk-intro">Over the years, in alphabetical order.</p>
 <ul class="spk-past">{"".join(f"<li>{esc(n)}</li>" for n in sorted(PAST, key=str.lower))}</ul>
</div></section>
<section class="c-cta" id="invite"><div class="wrap c-cta__in">
 <div><h2>Organizing an event or a team workshop?</h2><p class="v2-cta__sub">Tell me about the audience and the date, and I will tell you what I would bring.</p></div>
 <div class="c-cta__act"><a class="btn btn--ink" href="{invite}" data-event="speaking_close_invite">Invite me to speak</a>
  <p class="c-cta__quiet"><a href="/contact.html" data-event="speaking_close_lets_talk">Let&rsquo;s Talk</a> &middot; <a href="/insights.html" data-event="speaking_close_insights">Back to Insights</a></p></div>
</div></section>
</main>
''' + FOOT + TAIL
    path = os.path.join(ROOT, "insights/speaking/index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(s)

if __name__ == "__main__":
    speaking(); print("extras built")
