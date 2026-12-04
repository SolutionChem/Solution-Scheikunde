"""Maakt de tekeningen naast de site (assets/img/thema/<thema>-links.svg en -rechts.svg).
Per thema (zie 'thema' bij een hoofdstuk in data.js) een linker- en rechterstrook van 300 x 1000,
in de kleuren van de huisstijl. "home" is een combinatie voor de startpagina en de leerjaarpagina.
Gebruik: python3 assets/img/thema/maak-themas.py (alleen nodig na een aanpassing hieronder)."""
import math, os

UIT = os.path.dirname(os.path.abspath(__file__)) + "/"
N = "#163a63"; L = "#dbe8f5"; L2 = "#eef4fb"; Y = "#f4c20d"; OR = "#e8890c"; GR = "#9aa5b4"
RO = "#f0948a"; ME = "#f8e39b"; BL = "#5aaee0"; GROEN = "#5bb37a"
FONT = "Inter, Helvetica, Arial, sans-serif"
SW = 2.4  # lijndikte


def svg(inhoud):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 1000" fill="none" stroke="{N}" '
            f'stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round">{inhoud}</svg>')


def g(inhoud, x=0, y=0, rot=0, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{inhoud}</g>'


def tekst(x, y, t, size=20, w=700, kleur=N, anchor="middle"):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{w}" fill="{kleur}" '
            f'stroke="none" text-anchor="{anchor}" dominant-baseline="central">{t}</text>')


def sub(t):  # cijfers als subscript (tspan)
    out = ""
    for ch in t:
        out += f'<tspan baseline-shift="sub" font-size="70%">{ch}</tspan>' if ch.isdigit() else ch
    return out

# ---------- onderdelen ----------

def tegel(sym, nr="", massa="", kleur=L, s=70):
    h = s / 2
    o = f'<rect x="{-h}" y="{-h}" width="{s}" height="{s}" rx="6" fill="{kleur}"/>'
    o += f'<rect x="{-h + 5}" y="{-h + 5}" width="{s - 10}" height="{s - 10}" rx="3" stroke-width="1" stroke="#fff"/>'
    o += tekst(0, 4, sym, s * .42)
    if nr: o += tekst(-h + 9, h - 11, nr, s * .17, 600, anchor="start")
    if massa: o += tekst(-h + 9, -h + 12, massa, s * .16, 500, anchor="start")
    return o


def bohr(schillen, r0=22, d=17, kern="", ev=True):
    o = ""
    for k, n in enumerate(schillen):
        r = r0 + k * d
        o += f'<circle r="{r}" stroke-width="1.6" stroke="{GR}"/>'
        laatste = k == len(schillen) - 1
        for i in range(n):
            a = 2 * math.pi * i / n - math.pi / 2 + k * .4
            o += f'<circle cx="{r * math.cos(a):.1f}" cy="{r * math.sin(a):.1f}" r="4.6" fill="{OR if laatste and ev else BL}" stroke="none"/>'
    o += f'<circle r="{r0 - 7}" fill="{Y}" stroke="none"/>'
    if kern: o += tekst(0, 1, kern, 12, 700)
    return o


def isotoop(m, z, sym):
    return (tekst(0, 0, sym, 44) + tekst(-24, -16, m, 17, 600, anchor="end") + tekst(-24, 18, z, 17, 600, anchor="end"))


def zoutrooster(n=4, d=34):
    o = ""
    for i in range(n):
        o += f'<line x1="0" y1="{i * d}" x2="{(n - 1) * d}" y2="{i * d}" stroke-width="1.4" stroke="{GR}"/>'
        o += f'<line x1="{i * d}" y1="0" x2="{i * d}" y2="{(n - 1) * d}" stroke-width="1.4" stroke="{GR}"/>'
    for i in range(n):
        for j in range(n):
            pos = (i + j) % 2 == 0
            o += f'<circle cx="{i * d}" cy="{j * d}" r="{10 if pos else 14}" fill="{GROEN if pos else RO}" stroke-width="1.4"/>'
            o += tekst(i * d, j * d, "+" if pos else "−", 13, 700)
    return o


def metaalrooster(n=4, d=36):
    o = ""
    for i in range(n):
        for j in range(n):
            o += f'<circle cx="{i * d}" cy="{j * d}" r="13" fill="{ME}" stroke-width="1.4"/>' + tekst(i * d, j * d, "+", 13)
    rand = (n - 1) * d
    for (x, y) in [(18, 6), (54, 30), (90, 12), (30, 50), (70, 64), (12, 88), (48, 98), (100, 82), (82, 106), (20, 120)]:
        if x > rand or y > rand: continue
        o += f'<circle cx="{x}" cy="{y}" r="3.6" fill="{OR}" stroke="none"/>'
    return o


def bal(x, y, r, sym, kleur):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{kleur}" stroke-width="1.6"/>' + tekst(x, y + 1, sym, r * .9)


def water():
    return (f'<line x1="0" y1="0" x2="-34" y2="26"/><line x1="0" y1="0" x2="34" y2="26"/>'
            + bal(-34, 26, 13, "H", "#fff") + bal(34, 26, 13, "H", "#fff") + bal(0, 0, 20, "O", RO))


def co2():
    return (f'<line x1="-44" y1="-4" x2="0" y2="-4"/><line x1="-44" y1="4" x2="0" y2="4"/>'
            f'<line x1="44" y1="-4" x2="0" y2="-4"/><line x1="44" y1="4" x2="0" y2="4"/>'
            + bal(-44, 0, 18, "O", RO) + bal(44, 0, 18, "O", RO) + bal(0, 0, 18, "C", "#b8bec7"))


def structuur(rijen, d=34, size=22):
    """Structuurformule met rechte hoeken. rijen: lijst van strings; ' ' = leeg, '-' en '|' = binding, '=' dubbel."""
    o = ""
    for j, rij in enumerate(rijen):
        for i, c in enumerate(rij):
            x, y = i * d / 2, j * d / 2
            if c == "-": o += f'<line x1="{x - 7}" y1="{y}" x2="{x + 7}" y2="{y}"/>'
            elif c == "=": o += f'<line x1="{x - 7}" y1="{y - 3.5}" x2="{x + 7}" y2="{y - 3.5}"/><line x1="{x - 7}" y1="{y + 3.5}" x2="{x + 7}" y2="{y + 3.5}"/>'
            elif c == "|": o += f'<line x1="{x}" y1="{y - 7}" x2="{x}" y2="{y + 7}"/>'
            elif c != " ": o += tekst(x, y + 1, c, size)
    return o


def erlenmeyer(vloeistof=L):
    return (f'<path d="M-12 -70 V-30 L-46 40 Q-50 50 -40 50 H40 Q50 50 46 40 L12 -30 V-70" fill="{L2}"/>'
            f'<path d="M-32 12 L-46 40 Q-50 50 -40 50 H40 Q50 50 46 40 L32 12 Z" fill="{vloeistof}" stroke="none"/>'
            f'<path d="M-12 -70 V-30 L-46 40 Q-50 50 -40 50 H40 Q50 50 46 40 L12 -30 V-70"/>'
            f'<line x1="-18" y1="-70" x2="18" y2="-70"/>'
            f'<circle cx="-8" cy="30" r="3" stroke-width="1.4"/><circle cx="10" cy="22" r="4" stroke-width="1.4"/><circle cx="2" cy="38" r="2.4" stroke-width="1.4"/>')


def bekerglas(vloeistof=L, h=90, w=74):
    a = w / 2
    return (f'<path d="M{-a} {-h / 2} V{h / 2 - 6} Q{-a} {h / 2} {-a + 6} {h / 2} H{a - 6} Q{a} {h / 2} {a} {h / 2 - 6} V{-h / 2}" fill="{L2}"/>'
            f'<rect x="{-a + 1}" y="{0}" width="{w - 2}" height="{h / 2 - 1}" rx="5" fill="{vloeistof}" stroke="none"/>'
            f'<path d="M{-a - 6} {-h / 2 - 4} L{-a} {-h / 2} V{h / 2 - 6} Q{-a} {h / 2} {-a + 6} {h / 2} H{a - 6} Q{a} {h / 2} {a} {h / 2 - 6} V{-h / 2}"/>'
            + "".join(f'<line x1="{a - 16}" y1="{y}" x2="{a}" y2="{y}" stroke-width="1.4"/>' for y in (-20, -4, 12, 28)))


def reageerbuis(vloeistof=L, h=120):
    return (f'<path d="M-14 {-h / 2} V{h / 2 - 14} A14 14 0 0 0 14 {h / 2 - 14} V{-h / 2}" fill="{L2}"/>'
            f'<path d="M-13 {h / 6} V{h / 2 - 14} A13 13 0 0 0 13 {h / 2 - 14} V{h / 6} Z" fill="{vloeistof}" stroke="none"/>'
            f'<path d="M-18 {-h / 2 - 3} L-14 {-h / 2} V{h / 2 - 14} A14 14 0 0 0 14 {h / 2 - 14} V{-h / 2} L18 {-h / 2 - 3}"/>')


def vlam(s=1):
    return g(f'<path d="M0 -60 C22 -30 30 -12 26 6 C22 26 -22 26 -26 6 C-30 -12 -10 -26 0 -60 Z" fill="#fbd38a"/>'
             f'<path d="M0 -26 C10 -12 14 -2 11 8 C8 18 -8 18 -11 8 C-14 -2 -6 -12 0 -26 Z" fill="{BL}" stroke="none" opacity=".8"/>', s=s)


def brander():
    return (vlam(.9).replace('translate(0 0)', 'translate(0 -58)')
            + f'<rect x="-12" y="-40" width="24" height="90" rx="3" fill="{L}"/>'
            + f'<rect x="-6" y="0" width="12" height="10" rx="2" fill="#fff" stroke-width="1.6"/>'
            + f'<path d="M-40 50 H40 L34 64 H-34 Z" fill="{L}"/><line x1="12" y1="30" x2="44" y2="30"/>')


def trechter():
    return (f'<path d="M-50 -46 H50 L8 6 V54 H-8 V6 Z" fill="{L2}"/>'
            f'<path d="M-40 -40 L0 4 L40 -40" stroke-width="1.6" stroke-dasharray="5 4"/>'
            f'<path d="M-30 -30 H30 L0 2 Z" fill="#e8d7b4" stroke="none" opacity=".8"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{N}" stroke="none"/>' for x, y in [(-14, -24), (0, -20), (12, -26), (-4, -12), (8, -14)])
            + f'<path d="M0 64 V78" stroke="{BL}" stroke-dasharray="2 6" stroke-width="3"/>')


def thermometer():
    return (f'<path d="M-9 -80 A9 9 0 0 1 9 -80 V30 A20 20 0 1 1 -9 30 Z" fill="#fff"/>'
            f'<circle cy="46" r="13" fill="#e0362c" stroke="none"/><rect x="-4" y="-30" width="8" height="70" fill="#e0362c" stroke="none"/>'
            + "".join(f'<line x1="9" y1="{y}" x2="{20 if k % 2 == 0 else 15}" y2="{y}" stroke-width="1.6"/>' for k, y in enumerate(range(-70, 30, 12))))


def fasen():
    def vak(x, deeltjes):
        o = f'<rect x="{x}" y="0" width="70" height="70" rx="6" fill="#fff"/>'
        return o + "".join(f'<circle cx="{x + a}" cy="{b}" r="6" fill="{BL}" stroke-width="1.2"/>' for a, b in deeltjes)
    vast = [(12 + 15 * i, 12 + 15 * j) for i in range(4) for j in range(4)]
    vl = [(10, 30), (24, 26), (38, 32), (52, 28), (60, 42), (14, 46), (28, 44), (44, 48), (20, 60), (36, 60), (52, 58), (62, 60)]
    gas = [(14, 16), (52, 12), (34, 40), (60, 56), (12, 58)]
    return vak(-115, vast) + vak(-35, vl) + vak(45, gas) + \
        f'<path d="M-42 35 h-6 m0 0 l4 -4 m-4 4 l4 4" stroke-width="1.6"/><path d="M38 35 h-6 m0 0 l4 -4 m-4 4 l4 4" stroke-width="1.6"/>'


def destillatie():
    kolf = f'<circle cx="0" cy="0" r="34" fill="{L2}"/><path d="M-30 14 A34 34 0 0 0 30 14 Z" fill="{L}" stroke="none"/><circle cx="0" cy="0" r="34"/>'
    kolf += f'<path d="M-8 -32 V-62 H8 V-32" fill="{L2}"/>'
    koeler = f'<path d="M8 -54 L120 10" stroke-width="10" stroke="{N}"/><path d="M8 -54 L120 10" stroke-width="6" stroke="{L2}"/>'
    koeler += f'<path d="M40 -46 L114 -4 L104 14 L30 -28 Z" fill="none" stroke-width="1.8"/>'
    return koeler + kolf + vlam(.5).replace('translate(0 0)', 'translate(0 64)') + g(reageerbuis(L, 60), 128, 40)


def vergelijking(t, size=19):
    return tekst(0, 0, t, size, 600)


def weegschaal(waarde="18,02 g"):
    return (f'<rect x="-66" y="0" width="132" height="34" rx="6" fill="{L}"/>'
            f'<rect x="-34" y="8" width="68" height="18" rx="3" fill="{N}"/>' + tekst(0, 17.5, waarde, 12, 700, "#8ff0b5")
            + f'<rect x="-74" y="-6" width="148" height="8" rx="3" fill="#fff"/>'
            + f'<path d="M-30 -6 C-32 -40 -24 -52 -16 -56 H16 C24 -52 32 -40 30 -6 Z" fill="#a9c9ec"/>'
            + f'<line x1="-14" y1="-56" x2="14" y2="-56" stroke="{OR}" stroke-width="4"/>' + tekst(0, -30, "1 mol", 13))


def verhoudingstabel():
    o = f'<rect x="-100" y="-30" width="200" height="60" rx="4" fill="#fff"/>'
    o += '<line x1="-100" y1="0" x2="100" y2="0" stroke-width="1.6"/><line x1="-30" y1="-30" x2="-30" y2="30" stroke-width="1.6"/><line x1="35" y1="-30" x2="35" y2="30" stroke-width="1.6"/>'
    o += tekst(-65, -15, "mol", 13, 600) + tekst(-65, 15, "gram", 13, 600) + tekst(2, -15, "1", 14) + tekst(2, 15, "18,02", 13) + tekst(68, -15, "?", 15, 700, OR) + tekst(68, 15, "36,0", 13)
    o += f'<path d="M5 34 Q35 52 62 36" stroke-width="1.6"/>'
    return o


def zak(t="1 mol"):
    return (f'<path d="M-26 40 C-30 0 -22 -18 -12 -24 H12 C22 -18 30 0 26 40 Z" fill="#a9c9ec"/>'
            f'<line x1="-12" y1="-24" x2="12" y2="-24" stroke="{OR}" stroke-width="4"/>' + tekst(0, 10, t, 12))


def bubbels():
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" stroke-width="1.6"/>' for x, y, r in [(0, 0, 8), (16, -22, 5), (-10, -38, 6), (6, -58, 4)])


def pijl():
    return '<path d="M-40 0 H36 M24 -10 L38 0 L24 10" stroke-width="3"/>'

# ---------- composities per thema (links en rechts) ----------
STOF_H = structuur(["  H  ", "  |  ", "H-C-H", "  |  ", "  H  "])
ETHANOL = structuur(["  H H    ", "  | |    ", "H-C-C-O-H", "  | |    ", "  H H    "], d=30, size=19)
NH3 = structuur(["H-N-H", "  |  ", "  H  "])

THEMAS = {
    "atomen": (
        [g(tegel("H", "1", "1,008"), 90, 150, -8), g(bohr([2, 4], kern="C"), 180, 330), g(tegel("Na", "11", "22,99", ME), 80, 520, 6),
         g(isotoop("12", "6", "C"), 200, 660), g(bohr([2, 8, 1]), 110, 840)],
        [g(bohr([2, 8], kern="Ne"), 160, 170), g(tegel("O", "8", "16,00", RO), 220, 360, 8), g(isotoop("37", "17", "Cl"), 110, 470),
         g(tegel("Si", "14", "28,09", BL), 90, 640, -6), g(tegel("Ca", "20", "40,08", ME), 210, 760, 10), g(bohr([2]), 120, 900)]),
    "stoffen": (
        [g(zoutrooster(), 90, 120), g(tekst(0, 0, "NaCl", 26), 150, 300), g(water(), 150, 420),
         g(metaalrooster(), 96, 560), g(structuur(["O=C=O"]), 150, 820)],
        [g(STOF_H, 120, 140), g(co2(), 150, 340), g(zoutrooster(3, 40), 110, 460), g(tekst(0, 0, "Al" + sub("2") + "O" + sub("3"), 26, 700), 150, 640),
         g(NH3, 115, 740), g(metaalrooster(3, 40), 110, 880)]),
    "eigenschappen": (
        [g(thermometer(), 80, 200), g(bekerglas(), 200, 210), g(fasen(), 150, 420), g(trechter(), 150, 610), g(bekerglas(L, 60, 50), 150, 720),
         g(erlenmeyer(), 110, 880)],
        [g(destillatie(), 90, 200), g(reageerbuis("#f6c9a8"), 200, 430), g(reageerbuis(L), 140, 450, 12), g(bekerglas("#cfe9d8"), 120, 650),
         g(thermometer(), 220, 700, 8), g(erlenmeyer("#f6c9a8"), 160, 900)]),
    "reacties": (
        [g(brander(), 150, 210), g(vergelijking("2 H" + sub("2") + " + O" + sub("2") + " → 2 H" + sub("2") + "O", 22), 150, 400),
         g(reageerbuis("#cfe9d8") + g(bubbels(), 0, 10), 110, 560), g(ETHANOL, 70, 720), g(tekst(0, 0, "beginstoffen", 16, 600) + g(pijl(), 0, 26, 0, .6) + tekst(0, 52, "reactieproducten", 16, 600), 150, 870)],
        [g(erlenmeyer("#f6c9a8") + g(bubbels(), 0, -40), 160, 180), g(vergelijking("CH" + sub("4") + " + 2 O" + sub("2"), 22), 150, 370),
         g(vergelijking("→ CO" + sub("2") + " + 2 H" + sub("2") + "O", 22), 150, 405), g(STOF_H, 120, 500), g(vlam(1.2), 150, 720),
         g(co2(), 150, 880)]),
    "rekenen": (
        [g(weegschaal(), 150, 220), g(tekst(0, 0, "6,02·10<tspan baseline-shift='super' font-size='65%'>23</tspan>", 30), 150, 360),
         g(zak("1 mol"), 90, 520) + g(zak("2 mol"), 200, 520), g(verhoudingstabel(), 150, 700), g(tekst(0, 0, "n = m / M", 26, 600), 150, 880)],
        [g(tekst(0, 0, "M = 18,02 g/mol", 22, 600), 150, 150), g(weegschaal("44,01 g"), 150, 330), g(tekst(0, 0, "1 mol", 34, 700), 150, 480),
         g(zak("6,02·10²³"), 150, 620).replace('font-size="12"', 'font-size="9"'), g(tekst(0, 0, "m = n · M", 26, 600), 150, 790), g(tegel("C", "6", "12,01", RO), 150, 900)]),
}
THEMAS["home"] = (
    [g(bohr([2, 8, 1]), 150, 200), g(zoutrooster(), 90, 400), g(erlenmeyer(), 150, 680), g(weegschaal(), 150, 900)],
    [g(tegel("O", "8", "16,00", RO), 150, 170, 8), g(brander(), 150, 400), g(water(), 150, 640), g(thermometer(), 150, 830)])

os.makedirs(UIT, exist_ok=True)
for naam, (links, rechts) in THEMAS.items():
    if naam in ("atomen",):   # al als illustratie (cutout): zie maak-atomen.py
        continue
    for kant, items in (("links", links), ("rechts", rechts)):
        open(f"{UIT}{naam}-{kant}.svg", "w").write(svg("".join(items)))
print("klaar:", sorted(os.listdir(UIT)))
