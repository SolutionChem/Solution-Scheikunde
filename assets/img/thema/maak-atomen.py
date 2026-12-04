"""Hoofdstuk 1 (Atoombouw en periodiek systeem): illustraties als 'cutout' naast de site.
Links: atoommodel van koolstof-12 (6 protonen, 6 neutronen; schillen K = 2, L = 4) in perspectief.
Rechts: een stukje periodiek systeem (periode 1-3) in de kleuren van §1.3."""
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
<linearGradient id="metaal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fdf1c6"/><stop offset="1" stop-color="#f3d77a"/></linearGradient>
<linearGradient id="nietmetaal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f8bdb5"/><stop offset="1" stop-color="#ec8478"/></linearGradient>
<linearGradient id="metalloide" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fd0f0"/><stop offset="1" stop-color="#4ea6dc"/></linearGradient>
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

# ---------- rechts: een stukje periodiek systeem (periode 1-3) ----------
# kleuren zoals in §1.3: metaal geel, niet-metaal rood, metalloide blauw
M, N, B = "metaal", "nietmetaal", "metalloide"
PS = [[("H", 1, N)] + [None] * 6 + [("He", 2, N)],
      [("Li", 3, M), ("Be", 4, M), ("B", 5, B), ("C", 6, N), ("N", 7, N), ("O", 8, N), ("F", 9, N), ("Ne", 10, N)],
      [("Na", 11, M), ("Mg", 12, M), ("Al", 13, M), ("Si", 14, B), ("P", 15, N), ("S", 16, N), ("Cl", 17, N), ("Ar", 18, N)]]
c, gap = 37, 4
w, h = 8 * c + 7 * gap, 3 * c + 2 * gap
ps = f'<rect x="{-w / 2 - 12}" y="{-h / 2 - 12}" width="{w + 24}" height="{h + 24}" rx="6" fill="#fff"/>'
for r, rij in enumerate(PS):
    for k, el in enumerate(rij):
        if not el: continue
        sym, nr, soort = el
        x, y = -w / 2 + k * (c + gap), -h / 2 + r * (c + gap)
        ps += f'<rect x="{x}" y="{y}" width="{c}" height="{c}" rx="3" fill="url(#{soort})" stroke="#11264a" stroke-opacity=".25"/>'
        ps += tekst(x + 4, y + 10, nr, 8, 500, "#11264a", "start")
        ps += tekst(x + c / 2, y + c * .74, sym, 15, 700, "#11264a")
rechts = f'<g transform="translate(200 420) rotate(-5)" filter="url(#schaduw)">{ps}</g>'
for x, y, r, g in [(90, 250, 7, "elektron"), (320, 700, 6, "neutron")]:
    rechts += bol(x, y, r, g, 'opacity=".85"')

open(UIT + "atomen-links.svg", "w").write(svg(400, 1000, links))
open(UIT + "atomen-rechts.svg", "w").write(svg(400, 1000, rechts))
print("klaar")
