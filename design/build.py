"""Draws every SVG in ../assets, in a light and a dark version.

    pip install fonttools brotli uharfbuzz
    python design/build.py

GitHub does not load web fonts inside images, so text is converted to outlines.
Change the words in CARDS and PILLS below, then run this again.
Each drawing shows its finished state when a reader prefers reduced motion.
"""
import io
import math
import random
from html import escape
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).parent
OUT = HERE.parent / "assets"

THEMES = {
    "dark": dict(
        ink="#fffaf4", soft="#c6bddd", faint="#62598a", stage="#1b1436", line="#43366f",
        violet="#9160ff", lilac="#b9a4ff", mint="#7cf0d6", blue="#8fb0ff", warn="#ff7d8c",
        paper="#2b2057", moon="#ede4fb", solid="#fffaf0", on_solid="#17102f",
        name=["#ffffff", "#d9c8ff", "#a99bff", "#68f4dd"], glow=.34, strand=.8),
    "light": dict(
        ink="#17102f", soft="#5b5277", faint="#a79bcb", stage="#f4f0fd", line="#d9cef5",
        violet="#6d43dc", lilac="#9f83ee", mint="#0fa893", blue="#4b74dd", warn="#d93a55",
        paper="#ffffff", moon="#d6c8fb", solid="#17102f", on_solid="#fffaf0",
        name=["#17102f", "#3b2389", "#5533bd", "#078f80"], glow=.16, strand=.75),
}


class Face:
    def __init__(self, file, weight):
        font = instantiateVariableFont(TTFont(HERE / "fonts" / file), {"wght": weight})
        font.flavor = None
        data = io.BytesIO()
        font.save(data)
        self.glyphs, self.order, self.cmap = font.getGlyphSet(), font.getGlyphOrder(), font.getBestCmap()
        self.hb = hb.Font(hb.Face(data.getvalue()))

    def shape(self, text, size, x=0, y=0, track=0):
        """Return ([path per glyph], width)."""
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf)
        s, start, out = size / 1000, x, []
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            pen = SVGPathPen(self.glyphs, lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
            self.glyphs[self.order[info.codepoint]].draw(TransformPen(pen, (s, 0, 0, -s, x + pos.x_offset * s, y)))
            out.append(pen.getCommands())
            x += pos.x_advance * s + track
        return out, x - start


DISPLAY = Face("bricolage-grotesque.woff2", 700)
BODY = Face("dm-sans.woff2", 450)
BOLD = Face("dm-sans.woff2", 600)
RUPEE = Face("dm-sans-ext.woff2", 600)


def text(face, s, size, x, y, fill, anchor="start", extra=""):
    parts, width = [], 0
    runs = [(RUPEE, "₹"), (face, s[1:])] if s.startswith("₹") else [(face, s)]
    for f, run in runs:
        p, w = f.shape(run, size, x + width, y)
        parts += p
        width += w
    dx = {"start": 0, "middle": -width / 2, "end": -width}[anchor]
    move = f' transform="translate({dx:.1f})"' if dx else ""
    return f'<g{extra}><path{move} fill="{fill}" d="{"".join(parts)}"/></g>'


def save(name, theme, w, h, title, css, body):
    css += "\n@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    (OUT / f"{name}-{theme}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
        f"<title>{escape(title)}</title><style>{css}</style>{body}</svg>\n")


# ---------------------------------------------------------------- hero

def hero(theme, c):
    W, H, cx, cy, R, r, N = 1000, 570, 500, 232, 212, 174, 22
    water = cy + R + 8
    rng = random.Random(4)

    def strands(draw=True, n=N, stroke="url(#ring)", width=1.7, half=None):
        out = []
        for i in range(n):
            if half is not None and i % 2 != half:
                continue
            style = f' class="s" pathLength="1" style="animation-delay:{i * .02:.2f}s"' if draw else ""
            # Turned in the path itself: a transform would turn the gradient too.
            deg = i * 180 / n
            x, y = R * math.cos(math.radians(deg)), R * math.sin(math.radians(deg))
            arc = f"A{R} {r} {deg:.2f} 0 1 "
            out.append(f'<path d="M{x:.1f} {y:.1f}{arc}{-x:.1f} {-y:.1f}{arc}{x:.1f} {y:.1f}"{style}/>')
        return f'<g fill="none" stroke="{stroke}" stroke-width="{width}">{"".join(out)}</g>'

    # Two halves of the weave sway against each other, so the lattice shimmers
    # while mint stays at the top and violet at the bottom.
    ring = (f'<g transform="translate({cx} {cy})"><g class="breathe" opacity="{c["strand"]}">'
            f'<g class="turn">{strands(half=0)}</g><g class="turn back">{strands(half=1)}</g></g></g>')

    glyphs, width = DISPLAY.shape("Manish", 214, 0, 0, -5)
    x0, base = cx - width / 2 + 2, cy + 66
    letters = "".join(f'<path d="{g}"/>' for g in glyphs)
    name = f'<g transform="translate({x0:.1f} {base})" fill="url(#name)">{letters}</g>'

    # The reflection is cut into strips that slide out of step, like water.
    strips, defs, y, i = [], [], water, 0
    while y < H:
        h = 5 + i * 1.1
        defs.append(f'<clipPath id="w{i}"><rect x="0" y="{y:.1f}" width="{W}" height="{h + .4:.1f}"/></clipPath>')
        strips.append(f'<g clip-path="url(#w{i})"><g class="wave" style="animation-delay:{-i * .4:.2f}s;--d:{1.5 + i * .8:.1f}px">'
                      f'<g transform="translate({cx} {water + R * .62:.1f}) scale(1 -.62)">{strands(False, N, "url(#wet)", 2)}</g></g></g>')
        y += h
        i += 1

    planets = ""
    for x, y, rad, col in [(118, 128, 13, "a"), (196, 58, 4, "m"), (66, 292, 5, "v"), (868, 92, 11, "v"),
                           (906, 70, 4.5, "v"), (938, 300, 7, "m"), (814, 34, 3, "a"), (158, 388, 8, "m"), (842, 404, 4, "a")]:
        planets += (f'<circle class="float" style="animation-delay:{-rng.uniform(0, 9):.1f}s;animation-duration:{rng.uniform(8, 13):.1f}s" '
                    f'cx="{x}" cy="{y}" r="{rad}" fill="url(#p{col})"/>')

    def ball(key, hi, lo):
        return f'<radialGradient id="p{key}" cx=".35" cy=".3" r=".8"><stop stop-color="{hi}"/><stop offset="1" stop-color="{lo}"/></radialGradient>'

    n = c["name"]
    body = f"""<defs>
<linearGradient id="ring" gradientUnits="userSpaceOnUse" x1="40" y1="-{R}" x2="-40" y2="{R}"><stop stop-color="{c['mint']}"/><stop offset=".5" stop-color="{c['blue']}"/><stop offset="1" stop-color="{c['violet']}"/></linearGradient>
<linearGradient id="wet" gradientUnits="userSpaceOnUse" x1="0" y1="{R}" x2="0" y2="{R - 185}"><stop stop-color="{c['violet']}" stop-opacity=".95"/><stop offset=".45" stop-color="{c['blue']}" stop-opacity=".45"/><stop offset="1" stop-color="{c['blue']}" stop-opacity="0"/></linearGradient>
<linearGradient id="name" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{width:.0f}" y2="0"><stop stop-color="{n[0]}"/><stop offset=".4" stop-color="{n[1]}"/><stop offset=".7" stop-color="{n[2]}"/><stop offset="1" stop-color="{n[3]}"/></linearGradient>
<radialGradient id="g1"><stop stop-color="{c['mint']}" stop-opacity="{c['glow']}"/><stop offset="1" stop-color="{c['mint']}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop stop-color="{c['violet']}" stop-opacity="{c['glow'] + .1:.2f}"/><stop offset="1" stop-color="{c['violet']}" stop-opacity="0"/></radialGradient>
{ball('a', '#f2b583', '#8a4f2c')}{ball('v', '#cdb7ff', '#5533bd')}{ball('m', '#a5f5e2', '#1b8f7d')}
<clipPath id="front"><rect width="{cx}" height="{H}"/></clipPath><clipPath id="behind"><rect x="{cx}" width="{cx}" height="{H}"/></clipPath>{"".join(defs)}</defs>
<g class="glow"><ellipse cx="470" cy="150" rx="400" ry="150" fill="url(#g1)"/><ellipse cx="535" cy="335" rx="420" ry="190" fill="url(#g2)"/></g>
{planets}<g class="late">{"".join(strips)}</g><g clip-path="url(#behind)">{ring}</g>{name}<g clip-path="url(#front)">{ring}</g>"""
    css = """
.turn{animation:turn 16s ease-in-out infinite alternate}.back{animation-direction:alternate-reverse}
.breathe{animation:breathe 9s ease-in-out infinite}
.s{stroke-dasharray:1;animation:draw 1.4s cubic-bezier(.6,0,.2,1) backwards}
.late{animation:fade 1.2s .8s backwards}
.wave{animation:wave 4.4s ease-in-out infinite}
.float{animation:float 10s ease-in-out infinite}
.glow{animation:glow 9s ease-in-out infinite}
@keyframes turn{from{transform:rotate(-16deg)}to{transform:rotate(16deg)}}
@keyframes breathe{0%,100%{transform:scale(1.03,.975)}50%{transform:scale(.975,1.025)}}
@keyframes draw{from{stroke-dashoffset:1}}
@keyframes fade{from{opacity:0}}
@keyframes wave{0%,100%{transform:translateX(calc(var(--d)*-1))}50%{transform:translateX(var(--d))}}
@keyframes float{0%,100%{transform:translateY(-7px)}50%{transform:translateY(8px)}}
@keyframes glow{0%,100%{opacity:.75}50%{opacity:1}}"""
    save("hero", theme, W, H, "Manish", css, body)


# ---------------------------------------------------------------- project scenes (400 x 168)

def nexcord(c):
    """Two bookings clash. A free slot is proposed, someone approves, the booking moves."""
    lanes = "".join(f'<path d="M40 {y}H360" stroke="{c["line"]}" stroke-width="30" stroke-linecap="round" opacity=".45"/>' for y in (42, 84, 126))
    block = lambda x, y, w, fill, extra="": f'<rect x="{x}" y="{y - 12}" width="{w}" height="24" rx="8" fill="{fill}"{extra}/>'
    body = (lanes + block(44, 42, 116, c["violet"]) + block(262, 42, 78, c["lilac"]) + block(44, 84, 62, c["lilac"]) + block(196, 126, 144, c["violet"])
            + block(128, 84, 112, "none", f' class="slot" stroke="{c["mint"]}" stroke-width="2" stroke-dasharray="5 5"')
            + f'<g class="move">{block(128, 84, 112, c["mint"])}{block(128, 84, 112, c["warn"], ' class="clash"')}</g>'
            + f'<g class="ok"><circle cx="286" cy="84" r="15" fill="{c["mint"]}"/><path d="M279 84l5 5 9-10" fill="none" stroke="{c["stage"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>')
    css = """.clash{opacity:0;animation:clash 8s infinite}.move{animation:move 8s cubic-bezier(.6,0,.2,1) infinite}
.slot{opacity:0;animation:slot 8s infinite}.ok{transform-origin:286px 84px;animation:ok 8s cubic-bezier(.3,1.5,.5,1) infinite}
@keyframes clash{0%,8%,16%{opacity:1}4%,12%{opacity:.55}20%,44%{opacity:1}54%,96%{opacity:0}100%{opacity:1}}
@keyframes move{0%,42%{transform:translateY(-42px)}54%,94%{transform:none}100%{transform:translateY(-42px)}}
@keyframes slot{0%,18%{opacity:0}24%,48%{opacity:1}56%,100%{opacity:0}}
@keyframes ok{0%,32%{transform:scale(0)}38%,90%{transform:none}95%,100%{transform:scale(0)}}"""
    return css, body


def invoice(c):
    """The invoice is read line by line and the two wrong numbers are circled."""
    t = lambda s, x, y, fill, face=BOLD, size=17, a="end": text(face, s, size, x, y, fill, a)
    body = f'<rect x="62" y="18" width="276" height="132" rx="10" fill="{c["paper"]}"/>'
    body += t("Billed", 236, 47, c["soft"], BODY, 14) + t("Agreed", 312, 47, c["soft"], BODY, 14)
    for y, label, a, b in ((82, "Unit price", "₹120", "₹100"), (120, "Quantity", "50", "40")):
        body += f'<path d="M84 {y - 25}H316" stroke="{c["line"]}"/>'
        body += t(label, 84, y, c["ink"], BODY, 16, "start") + t(a, 236, y, c["ink"]) + t(b, 312, y, c["ink"])
    for i, (y, w) in enumerate(((76, 58), (114, 44))):
        body += f'<rect class="c c{i}" x="{246 - w}" y="{y - 15}" width="{w}" height="30" rx="15" pathLength="1" fill="none" stroke="{c["warn"]}" stroke-width="2.5"/>'
    body += f'<rect class="scan" x="52" y="17" width="296" height="3" rx="1.5" fill="{c["mint"]}"/>'
    css = """.scan{opacity:0;animation:scan 7s ease-in-out infinite}.c{stroke-dasharray:1}.c0{animation:c0 7s infinite}.c1{animation:c1 7s infinite}
@keyframes scan{0%{opacity:0;transform:none}5%{opacity:1}38%{opacity:1;transform:translateY(131px)}43%,100%{opacity:0;transform:translateY(131px)}}
@keyframes c0{0%,20%{stroke-dashoffset:1;opacity:0}21%{opacity:1}32%,92%{stroke-dashoffset:0;opacity:1}98%,100%{stroke-dashoffset:0;opacity:0}}
@keyframes c1{0%,30%{stroke-dashoffset:1;opacity:0}31%{opacity:1}42%,92%{stroke-dashoffset:0;opacity:1}98%,100%{stroke-dashoffset:0;opacity:0}}"""
    return css, body


def maun(c):
    """Betaal hangs in front of the moon. His voice moves; then silence."""
    rng = random.Random(7)
    bars = ""
    for side in (-1, 1):
        for i in range(9):
            h = rng.uniform(16, 58) * (1 - i * .06)
            x = 200 + side * (82 + i * 12)
            bars += (f'<rect class="b" style="animation-duration:{rng.uniform(.5, .9):.2f}s;animation-delay:{-rng.random():.2f}s" '
                     f'x="{x - 2.5}" y="{92 - h / 2:.1f}" width="5" height="{h:.1f}" rx="2.5" fill="{c["violet"] if i % 3 else c["mint"]}"/>')
    ghost = (f'<path d="M200 14V44" stroke="{c["on_solid"] if c["ink"] == "#fffaf4" else c["ink"]}" stroke-width="3"/>'
             f'<path d="M178 48q5.500-9 11 0q5.500-9 11 0q5.500-9 11 0q5.500-9 11 0V92a22 22 0 0 1-44 0z" fill="#17102f"/>'
             f'<circle cx="192" cy="93" r="3.600" fill="{c["moon"]}"/><circle cx="208" cy="93" r="3.600" fill="{c["moon"]}"/>'
             f'<ellipse class="mouth" cx="200" cy="83" rx="4" ry="3.500" fill="{c["moon"]}"/>')
    body = (f'<circle cx="200" cy="84" r="60" fill="{c["moon"]}"/><g class="talk">{bars}</g>'
            f'<path d="M92 12C140 20 170 8 206 14S280 20 316 9" fill="none" stroke="{c["faint"]}" stroke-width="6" stroke-linecap="round"/>'
            f'<g class="sway">{ghost}</g>')
    css = """.b{transform-box:fill-box;transform-origin:center;animation:b .7s ease-in-out infinite alternate}
.talk{transform-origin:200px 92px;animation:talk 8s ease-in-out infinite}.sway{transform-origin:200px 14px;animation:sway 4s ease-in-out infinite}
.mouth{transform-origin:200px 83px;animation:mouth 8s infinite}
@keyframes b{from{transform:scaleY(.25)}}@keyframes sway{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}
@keyframes talk{0%,52%{transform:none;opacity:1}60%,90%{transform:scaleY(.07);opacity:.6}98%,100%{transform:none;opacity:1}}
@keyframes mouth{0%,8%,16%,24%,32%,40%,48%{transform:none}4%,12%,20%,28%,36%,44%,54%,94%{transform:scaleY(.25)}100%{transform:none}}"""
    return css, body


def ghostnet(c):
    """A phone carries a report across a gap, then brings the receipt back."""
    phone = lambda x, y, tint: (f'<rect x="{x}" y="{y}" width="42" height="74" rx="9" fill="{c["paper"]}" stroke="{tint}" stroke-width="2.5"/>'
                                f'<path d="M{x + 16} {y + 65}h10" stroke="{tint}" stroke-width="2.500" stroke-linecap="round"/>')
    body = (f'<path d="M100 84H292" stroke="{c["line"]}" stroke-width="3" stroke-dasharray="1 10" stroke-linecap="round"/>'
            + phone(40, 47, c["lilac"])
            + f'<rect x="306" y="44" width="70" height="52" rx="7" fill="{c["paper"]}" stroke="{c["lilac"]}" stroke-width="2.5"/><path d="M296 106H386" stroke="{c["lilac"]}" stroke-width="7" stroke-linecap="round"/>'
            + f'<g class="walk">{phone(98, 47, c["violet"])}</g>'
            + f'<g class="mail"><rect x="49" y="72" width="24" height="17" rx="3.500" fill="{c["warn"]}"/><path d="M52 75.500l9 6.500 9-6.500" fill="none" stroke="{c["paper"]}" stroke-width="2"/></g>'
            + f'<g class="ack"><circle cx="61" cy="80" r="11" fill="{c["mint"]}"/><path d="M56 80l4 4 7-8" fill="none" stroke="{c["paper"]}" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round"/></g>')
    css = """.walk{animation:walk 9s ease-in-out infinite}.mail{opacity:0;animation:mail 9s ease-in-out infinite}.ack{animation:ack 9s ease-in-out infinite}
@keyframes walk{0%,14%{transform:none}38%,58%{transform:translateX(150px)}82%,100%{transform:none}}
@keyframes mail{0%,6%{transform:none;opacity:1}12%,14%{transform:translateX(58px);opacity:1}38%,40%{transform:translateX(208px);opacity:1}46%,49%{transform:translateX(280px);opacity:1}51%,97%{transform:translateX(280px);opacity:0}98%{transform:none;opacity:0}100%{transform:none;opacity:1}}
@keyframes ack{0%,48%{transform:translateX(280px);opacity:0}51%,53%{transform:translateX(280px);opacity:1}58%{transform:translateX(208px)}82%,84%{transform:translateX(58px)}90%,96%{transform:none;opacity:1}98%,100%{transform:none;opacity:0}}"""
    return css, body


def forceboard(c):
    """A practice heatmap fills in, day by day."""
    rng = random.Random(12)
    cols, rows, size, gap = 17, 6, 15, 5
    x0, y0 = (400 - cols * (size + gap) + gap) / 2, (168 - rows * (size + gap) + gap) / 2
    body = ""
    for i in range(cols):
        cells = ""
        for j in range(rows):
            x, y = x0 + i * (size + gap), y0 + j * (size + gap)
            body += f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="4" fill="{c["line"]}" opacity=".5"/>'
            level = rng.random() + i * .018
            if level > .42:
                fill = c["mint"] if level > .95 else c["violet"]
                cells += f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="4" fill="{fill}" opacity="{min(1, .3 + level * .7):.2f}"/>'
        body += f'<g class="d" style="animation-delay:{i * .16:.2f}s">{cells}</g>'
    css = """.d{animation:d 8s infinite both}
@keyframes d{0%{opacity:0;transform:translateY(5px)}4%,62%{opacity:1;transform:none}68%,100%{opacity:0;transform:none}}"""
    return css, body


def sif(c):
    """Among many reports, one is flagged and linked to similar past ones."""
    pts = [(48 + i * 38 + (j % 2) * 19, 30 + j * 36) for j in range(4) for i in range(8 + (j + 1) % 2)]
    hit, like = (219, 66), [(86, 102), (295, 138), (314, 30)]
    like = [min(pts, key=lambda p: math.dist(p, q)) for q in like]
    hit = min(pts, key=lambda p: math.dist(p, hit))
    note = lambda p, fill, cls="": f'<rect x="{p[0] - 9}" y="{p[1] - 11}" width="18" height="22" rx="4" fill="{fill}"{cls}/>'
    body = "".join(note(p, c["line"]) for p in pts)
    body += "".join(f'<path class="k" pathLength="1" d="M{hit[0]} {hit[1]}L{p[0]} {p[1]}" stroke="{c["lilac"]}" stroke-width="2"/>' for p in like)
    body += "".join(note(p, c["lilac"], ' class="m"') for p in like)
    body += f'<circle class="r" cx="{hit[0]}" cy="{hit[1]}" r="23" fill="none" stroke="{c["warn"]}" stroke-width="2.500"/>' + note(hit, c["warn"], ' class="h"')
    body += f'<rect class="sweep" x="24" y="10" width="3" height="148" rx="1.5" fill="{c["mint"]}"/>'
    css = f""".sweep{{opacity:0;animation:sweep 8s ease-in-out infinite}}.h,.r{{animation:h 8s infinite}}.r{{transform-origin:{hit[0]}px {hit[1]}px;animation:r 8s infinite}}
.k{{stroke-dasharray:1;animation:k 8s infinite}}.m{{animation:m 8s infinite}}
@keyframes sweep{{0%{{opacity:0;transform:none}}4%{{opacity:1}}38%{{opacity:1;transform:translateX(349px)}}42%,100%{{opacity:0;transform:translateX(349px)}}}}
@keyframes h{{0%,21%{{opacity:0}}23%,93%{{opacity:1}}98%,100%{{opacity:0}}}}
@keyframes r{{0%,22%{{opacity:0;transform:scale(.4)}}30%,93%{{opacity:1;transform:none}}98%,100%{{opacity:0}}}}
@keyframes k{{0%,42%{{stroke-dashoffset:1;opacity:0}}43%{{opacity:1}}56%,93%{{stroke-dashoffset:0;opacity:1}}98%,100%{{stroke-dashoffset:0;opacity:0}}}}
@keyframes m{{0%,52%{{opacity:0}}58%,93%{{opacity:1}}98%,100%{{opacity:0}}}}"""
    return css, body


CARDS = [
    ("nexcord", nexcord, "NexCord", "Untangles event clashes, with your approval"),
    ("invoice-reviewer", invoice, "Invoice Reviewer", "Catches wrong prices and short deliveries"),
    ("maun", maun, "Maun", "A Hindi voice game played with your silence"),
    ("ghostnet", ghostnet, "GHOSTNET", "Carries reports between phones that are offline"),
    ("forceboard", forceboard, "Forceboard", "Tracks Codeforces practice without a to-do list"),
    ("sifsentinel", sif, "SIFSentinel", "Spots the near misses that could turn serious"),
]

PILLS = [("website", "Visit my website", True), ("resume", "Resume", False), ("linkedin", "LinkedIn", False), ("email", "Email", False)]


def card(theme, c, slug, scene, title, line):
    css, art = scene(c)
    body = (f'<defs><clipPath id="stage"><rect width="400" height="168" rx="18"/></clipPath></defs>'
            f'<rect width="400" height="168" rx="18" fill="{c["stage"]}"/><g clip-path="url(#stage)">{art}</g>'
            + text(DISPLAY, title, 25, 2, 203, c["ink"]) + text(BODY, line, 16.5, 2, 229, c["soft"]))
    save(slug, theme, 400, 250, f"{title}. {line}.", css, body)


def pill(theme, c, slug, label, primary):
    _, w = BOLD.shape(label, 16)
    w = round(w + 44)
    if primary:
        body = f'<rect x="1" y="1" width="{w - 2}" height="42" rx="21" fill="{c["solid"]}"/>'
    else:
        body = (f'<defs><linearGradient id="e" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{c["mint"]}"/><stop offset="1" stop-color="{c["violet"]}"/></linearGradient></defs>'
                f'<rect x="1.5" y="1.5" width="{w - 3}" height="41" rx="20.500" fill="none" stroke="url(#e)" stroke-width="1.500"/>')
    body += text(BOLD, label, 16, w / 2, 27.500, c["on_solid"] if primary else c["ink"], "middle")
    save(f"link-{slug}", theme, w, 44, label, "", body)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for theme, c in THEMES.items():
        hero(theme, c)
        for item in CARDS:
            card(theme, c, *item)
        for item in PILLS:
            pill(theme, c, *item)
