#!/usr/bin/env python3
"""Writes the two brand framework graphics. Run: python3 _lab/graphics.py"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CY, BONE, INK = "#00C9DE", "#F2F0E9", "#080B12"
FONT = "IBM Plex Mono, ui-monospace, Menlo, Consolas, monospace"

def grid(w, h, step=26):
    g = "".join(f'<path d="M{x} 0V{h}"/>' for x in range(step, w, step)) + "".join(f'<path d="M0 {y}H{w}"/>' for y in range(step, h, step))
    return f'<g stroke="{CY}" stroke-opacity=".08" stroke-width="1" fill="none">{g}</g>'

def orb(cx, cy, r, color, op=1):
    return (f'<g fill="none" stroke="{color}" stroke-opacity="{op}"><circle cx="{cx}" cy="{cy}" r="{r}" stroke-width="1.6"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.55:.1f}" ry="{r}" stroke-width="1" stroke-opacity=".45"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*0.32:.1f}" stroke-width="1" stroke-opacity=".3"/></g>')

def hexa(cx, cy, r):
    import math
    pts = " ".join(f"{cx + r*math.cos(math.radians(60*i+30)):.1f},{cy + r*math.sin(math.radians(60*i+30)):.1f}" for i in range(6))
    return f'<polygon points="{pts}" fill="{CY}"/>'

def label(x, y, t, anchor="middle", size=15):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" font-weight="600" letter-spacing="1.4" fill="{BONE}">{t}</text>'

def framework():
    w, h = 520, 400
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t"><title id="t">Digital realities, physical realities and human experience overlap. Blue Se7en works where all three meet.</title>'
    s += f'<rect width="{w}" height="{h}" fill="#0A1322"/>' + grid(w, h)
    s += f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" fill="none" stroke="{CY}" stroke-opacity=".35"/>'
    s += orb(205, 168, 100, CY, .95) + orb(315, 168, 100, CY, .75) + orb(260, 262, 100, BONE, .8)
    s += hexa(260, 200, 38) + f'<text x="260" y="198" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="{INK}">BLUE</text><text x="260" y="214" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="{INK}">SE7EN</text>'
    s += label(150, 38, "DIGITAL") + label(150, 56, "REALITIES") + label(370, 38, "PHYSICAL") + label(370, 56, "REALITIES") + label(260, 386, "HUMAN EXPERIENCE")
    return s + "</svg>"

def opportunity():
    w, h = 520, 400
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t"><title id="t">Where new technology and audience behavior overlap, an opportunity appears.</title>'
    s += f'<rect width="{w}" height="{h}" fill="#0A1322"/>' + grid(w, h)
    s += f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" fill="none" stroke="{CY}" stroke-opacity=".35"/>'
    s += f'<clipPath id="l"><circle cx="318" cy="205" r="120"/></clipPath><circle cx="202" cy="205" r="120" fill="{CY}" fill-opacity=".14" clip-path="url(#l)"/>'
    s += orb(202, 205, 120, CY, .95) + orb(318, 205, 120, BONE, .8)
    s += hexa(260, 205, 30) + f'<circle cx="260" cy="205" r="6" fill="{INK}"/>'
    s += label(120, 360, "TECHNOLOGY", size=14) + label(400, 360, "AUDIENCE", size=14) + label(260, 44, "THE OPPORTUNITY", size=14)
    s += f'<path d="M260 52V166" stroke="{CY}" stroke-opacity=".6" stroke-dasharray="3 5"/>'
    return s + "</svg>"

def opmodel():
    w, h = 480, 340
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t"><title id="t">Operating model: executive production leadership by Brian Selzer sits at the centre, connected to creative development, technical development and production partners assembled for each project, working alongside the client team.</title>'
    s += f'<rect width="{w}" height="{h}" fill="#0A1322"/>' + grid(w, h)
    s += f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" fill="none" stroke="{CY}" stroke-opacity=".35"/>'
    cx, cy = 240, 168
    nodes = [(88, 70, "CREATIVE", "DEVELOPMENT"), (392, 70, "TECHNICAL", "DEVELOPMENT"), (88, 266, "PRODUCTION", "PARTNERS"), (392, 266, "CLIENT", "TEAM")]
    for x, y, a_, b_ in nodes:
        s += f'<path d="M{cx} {cy}L{x} {y}" stroke="{CY}" stroke-opacity=".6" stroke-width="1.4" stroke-dasharray="4 6"/>'
    for x, y, a_, b_ in nodes:
        solid = a_ == "CLIENT"
        s += f'<rect x="{x-72}" y="{y-27}" width="144" height="54" fill="#0A1322" stroke="{BONE if solid else CY}" stroke-opacity=".85" stroke-width="1.4"/>'
        s += label(x, y-3, a_, size=14) + label(x, y+16, b_, size=14)
    s += orb(cx, cy, 66, CY, .9) + hexa(cx, cy, 52)
    s += f'<text x="{cx}" y="{cy-4}" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" letter-spacing=".4" fill="{INK}">EXECUTIVE</text><text x="{cx}" y="{cy+11}" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" letter-spacing=".4" fill="{INK}">PRODUCTION</text>'
    s += f'<rect x="{cx-58}" y="{cy+72}" width="116" height="24" rx="12" fill="#0A1322" stroke="{BONE}" stroke-opacity=".9" stroke-width="1.2"/><text x="{cx}" y="{cy+88}" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="700" letter-spacing="1" fill="{BONE}">BRIAN SELZER</text>'
    s += label(cx, 326, "ASSEMBLED FOR EACH PROJECT, SCALED TO THE SCOPE", size=10.5)
    return s + "</svg>"

if __name__ == "__main__":
    open(os.path.join(ROOT, "img/framework.svg"), "w").write(framework())
    open(os.path.join(ROOT, "img/opportunity.svg"), "w").write(opportunity())
    open(os.path.join(ROOT, "img/opmodel.svg"), "w").write(opmodel())
    print("graphics written")
