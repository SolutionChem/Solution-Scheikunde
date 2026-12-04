"""Hoofdstuk 1 (Atoombouw en periodiek systeem): illustraties als 'cutout' naast de site.
Links: atoommodel van koolstof-12 (6 protonen, 6 neutronen; schillen K = 2, L = 4) in perspectief.
Rechts: een diamant (zuivere koolstof) en een heliumballon."""
import math, random, sys

import os
UIT = os.path.dirname(os.path.abspath(__file__)) + "/"
FONT = "Helvetica Neue, Helvetica, Arial, sans-serif"

DEFS = """
<radialGradient id="proton" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#fff6c2"/><stop offset=".35" stop-color="#f8d23a"/><stop offset="1" stop-color="#b98a00"/></radialGradient>
<radialGradient id="neutron" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#ffffff"/><stop offset=".35" stop-color="#c3c9d2"/><stop offset="1" stop-color="#6b7480"/></radialGradient>
<radialGradient id="elektron" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#e9f6ff"/><stop offset=".4" stop-color="#4aa3ec"/><stop offset="1" stop-color="#14508f"/></radialGradient>
<radialGradient id="gloed" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/><stop offset=".35" stop-color="#cfe3f8" stop-opacity=".7"/><stop offset="1" stop-color="#dbe8f5" stop-opacity="0"/></radialGradient>
<radialGradient id="kerngloed" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff3b0" stop-opacity=".9"/><stop offset="1" stop-color="#f4c20d" stop-opacity="0"/></radialGradient>
<linearGradient id="tegelbg" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#1d3d70"/><stop offset=".55" stop-color="#13284d"/><stop offset="1" stop-color="#0b1a36"/></linearGradient>
<linearGradient id="glans" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".22"/><stop offset=".45" stop-color="#ffffff" stop-opacity="0"/></linearGradient>
<filter id="vlek" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="4"/>
  <feColorMatrix values="0 0 0 0 .6  0 0 0 0 .7  0 0 0 0 .95  0 0 0 .28 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="schaduw" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur in="SourceAlpha" stdDeviation="9"/><feOffset dx="6" dy="14"/>
  <feComponentTransfer><feFuncA type="linear" slope=".38"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="ballon" cx="38%" cy="30%" r="75%"><stop offset="0" stop-color="#5f8fcf"/><stop offset=".55" stop-color="#1d4a85"/><stop offset="1" stop-color="#0c1c39"/></radialGradient>
<filter id="zacht"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="waas"><feGaussianBlur stdDeviation="1.2"/></filter>
<filter id="gloeiring" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
"""


def svg(w, h, inhoud):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><defs>{DEFS}</defs>{inhoud}</svg>'


def tekst(x, y, t, size, w=700, kleur="#fff", anchor="middle", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{w}" fill="{kleur}" '
            f'text-anchor="{anchor}" {extra}>{t}</text>')


def tegel(sym, nr, naam, massa, s=150, filt="schaduw"):
    """Elementtegel zoals in het logo: navy, gevlekt, dunne witte binnenrand."""
    h = s / 2
    o = f'<g filter="url(#{filt})">'
    o += f'<rect x="{-h}" y="{-h * 1.18}" width="{s}" height="{s * 1.18}" rx="{s * .03}" fill="url(#tegelbg)"/>'
    o += f'<rect x="{-h}" y="{-h * 1.18}" width="{s}" height="{s * 1.18}" rx="{s * .03}" fill="#fff" filter="url(#vlek)"/>'
    o += f'<rect x="{-h}" y="{-h * 1.18}" width="{s}" height="{s * 1.18}" rx="{s * .03}" fill="url(#glans)"/>'
    i = s * .045
    o += f'<rect x="{-h + i}" y="{-h * 1.18 + i}" width="{s - 2 * i}" height="{s * 1.18 - 2 * i}" fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="{s * .012}"/>'
    o += tekst(-h + s * .12, -h * 1.18 + s * .2, nr, s * .12, 500)
    o += tekst(0, s * .1, sym, s * .46, 700)
    o += tekst(0, s * .33, naam, s * .1, 400)
    o += tekst(0, s * .45, massa, s * .1, 400)
    return o + "</g>"


def bol(x, y, r, grad, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#{grad})" {extra}/>'


def atoom(cx, cy):
    """Koolstof-12 in perspectief: schillen als gekantelde cirkels (K: 2 elektronen, L: 4)."""
    kant, schuin = -16, .40          # kanteling van het vlak van de schillen
    o = f'<circle cx="{cx}" cy="{cy}" r="195" fill="url(#gloed)"/>'
    ringen_achter, ringen_voor, elektronen = "", "", []
    for r, n, fase in [(92, 2, .3), (170, 4, .9)]:
        boog = lambda a0, a1: f'M {r * math.cos(a0):.1f} {r * schuin * math.sin(a0):.1f} A {r} {r * schuin} 0 0 1 {r * math.cos(a1):.1f} {r * schuin * math.sin(a1):.1f}'
        stijl = 'fill="none" stroke="#7fb4e6" stroke-linecap="round"'
        ringen_achter += f'<path d="{boog(math.pi, 2 * math.pi)}" {stijl} stroke-width="2.4" stroke-opacity=".55"/>'
        ringen_voor += f'<path d="{boog(0, math.pi)}" {stijl} stroke-width="3.2" filter="url(#gloeiring)"/>'
        for i in range(n):
            a = fase + 2 * math.pi * i / n
            elektronen.append((r * math.cos(a), r * schuin * math.sin(a), math.sin(a)))
    rot = f'transform="translate({cx} {cy}) rotate({kant})"'
    o += f'<g {rot}>{ringen_achter}'
    o += "".join(bol(x, y, 10 + 3 * z, "elektron", 'opacity=".75"') for x, y, z in elektronen if z < 0)
    o += '</g>'
    # kern: 6 protonen en 6 neutronen, achterste bolletjes eerst
    o += f'<circle cx="{cx}" cy="{cy}" r="85" fill="url(#kerngloed)"/>'
    random.seed(7)
    pos = [(0, 0, 18)]
    gouden = math.pi * (3 - math.sqrt(5))
    for k in range(11):
        yv = 1 - 2 * (k + .5) / 11
        rr = math.sqrt(1 - yv * yv)
        th = gouden * k
        pos.append((30 * rr * math.cos(th), 30 * yv, 30 * rr * math.sin(th)))
    soort = ["proton", "neutron"] * 6
    kern = sorted(zip(pos, soort), key=lambda p: p[0][2])
    o += "".join(bol(cx + x, cy + y, 19, s) for (x, y, z), s in kern)
    o += f'<g {rot}>{ringen_voor}'
    o += "".join(bol(x, y, 10 + 3 * z, "elektron", 'filter="url(#gloeiring)"') for x, y, z in elektronen if z >= 0)
    o += '</g>'
    return o


# ---------- links: atoom met de tegel van koolstof ----------
links = atoom(200, 330)
links += f'<g transform="translate(200 740) rotate(-6)">{tegel("C", "6", "Koolstof", "12,01", 165)}</g>'
for x, y, r, g in [(330, 120, 6, "elektron"), (70, 560, 7, "proton")]:
    links += bol(x, y, r, g, 'opacity=".8"')

# ---------- rechts: diamant (zuivere koolstof) en een heliumballon ----------
def diamant(cx, cy, s):
    """Briljant geslepen diamant, van opzij: kroon boven, paviljoen onder."""
    P = lambda x, y: (cx + x * s, cy + y * s)
    tafel = [P(x, -.62) for x in (-.55, -.18, .18, .55)]
    gord = [P(x, -.2) for x in (-1, -.62, -.2, .2, .62, 1)]
    punt = P(0, 1)
    tint = ["#ffffff", "#dbe8f5", "#a9cdee", "#eef4fb", "#7fb4e6", "#cfe3f8", "#5a95cf", "#ffffff"]
    vlakken = [  # kroon
        [gord[0], tafel[0], gord[1]], [gord[1], tafel[0], tafel[1], gord[2]], [gord[2], tafel[1], tafel[2], gord[3]],
        [gord[3], tafel[2], tafel[3], gord[4]], [gord[4], tafel[3], gord[5]],
        # paviljoen
        [gord[0], gord[1], P(-.42, .3)], [gord[1], gord[2], punt, P(-.42, .3)], [gord[2], gord[3], punt],
        [gord[3], gord[4], P(.42, .3), punt], [gord[4], gord[5], P(.42, .3)], [gord[0], P(-.42, .3), punt], [gord[5], P(.42, .3), punt]]
    kleur = ["#cfe3f8", "#ffffff", "#eef4fb", "#a9cdee", "#7fb4e6",
             "#5a95cf", "#a9cdee", "#ffffff", "#cfe3f8", "#3f7fbf", "#dbe8f5", "#2f6aa8"]
    o = f'<ellipse cx="{cx}" cy="{cy + 1.12 * s}" rx="{.6 * s}" ry="{.07 * s}" fill="#11264a" opacity=".16" filter="url(#zacht)"/>'
    o += f'<g filter="url(#schaduw)">'
    for v, k in zip(vlakken, kleur):
        o += '<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in v) + f'" fill="{k}" stroke="#ffffff" stroke-width="1.4" stroke-linejoin="round" stroke-opacity=".9"/>'
    # stervormige facetten in de kroon en lijnen in het paviljoen
    for i in range(3):
        m = ((tafel[i][0] + tafel[i + 1][0]) / 2, gord[0][1])
        o += f'<polygon points="{tafel[i][0]:.1f},{tafel[i][1]:.1f} {tafel[i + 1][0]:.1f},{tafel[i + 1][1]:.1f} {m[0]:.1f},{m[1]:.1f}" fill="#fff" opacity=".35" stroke="#fff" stroke-width="1"/>'
    for g in gord[1:5]:
        o += f'<line x1="{g[0]:.1f}" y1="{g[1]:.1f}" x2="{(g[0] + punt[0]) / 2 * 1 + (g[0] - punt[0]) * .1:.1f}" y2="{(g[1] + punt[1]) / 2:.1f}" stroke="#fff" stroke-opacity=".6" stroke-width="1"/>'
    o += '<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in [tafel[0], tafel[3], gord[5], punt, gord[0]]) + '" fill="url(#glans)"/>'
    return o + "</g>"


def glinster(x, y, r):
    return (f'<path d="M {x} {y - r} Q {x} {y} {x + r} {y} Q {x} {y} {x} {y + r} Q {x} {y} {x - r} {y} Q {x} {y} {x} {y - r} Z" '
            f'fill="#fff" filter="url(#gloeiring)"/>')


def ballon(cx, cy):
    o = (f'<path d="M {cx} {cy + 98} C {cx - 14} {cy + 150}, {cx + 20} {cy + 190}, {cx - 4} {cy + 250} S {cx + 10} {cy + 320}, {cx - 6} {cy + 360}" '
         f'fill="none" stroke="#11264a" stroke-opacity=".55" stroke-width="2"/>')
    o += '<g filter="url(#schaduw)">'
    o += f'<path d="M {cx - 8} {cy + 104} L {cx + 8} {cy + 104} L {cx} {cy + 92} Z" fill="#163a63"/>'
    o += f'<ellipse cx="{cx}" cy="{cy}" rx="80" ry="94" fill="url(#ballon)"/>'
    o += f'<ellipse cx="{cx - 30}" cy="{cy - 42}" rx="16" ry="28" fill="#fff" opacity=".45" transform="rotate(-28 {cx - 30} {cy - 42})"/>'
    o += tekst(cx, cy + 22, "He", 62, 700, "#fff", extra='opacity=".95"')
    return o + "</g>"


rechts = diamant(200, 300, 125)
rechts += glinster(112, 205, 16) + glinster(300, 232, 11) + glinster(285, 430, 8)
rechts += ballon(215, 680)

open(UIT + "atomen-links.svg", "w").write(svg(400, 1000, links))
open(UIT + "atomen-rechts.svg", "w").write(svg(400, 1000, rechts))
print("klaar")
