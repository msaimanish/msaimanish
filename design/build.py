"""Draws the one continuous line that runs down the profile.

    pip install fonttools brotli uharfbuzz
    python design/build.py

Each strip in ../assets is one slice of the page, in a light and a dark version.
The line leaves the bottom of one strip exactly where the next one picks it up,
so keep them in the order of STRIPS in the README.
GitHub does not load web fonts inside images, so text is converted to outlines.
"""
import io
import math
from html import escape
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).parent
OUT = HERE.parent / "assets"
W, LEFT, RIGHT, LINE = 846, 190, 656, 7

THEMES = {
    "light": dict(ink="#1d1833", soft="#575069", violet="#b9a4ff", mint="#6fe3c8", sun="#ffc84a", coral="#ff9a8b"),
    "dark": dict(ink="#f6f1ff", soft="#b3abc8", violet="#6a45d8", mint="#128a78", sun="#c98a12", coral="#d2503f"),
}
BALL = "#ffb01f"


class Face:
    def __init__(self, file, weight):
        font = instantiateVariableFont(TTFont(HERE / "fonts" / file), {"wght": weight})
        font.flavor = None
        data = io.BytesIO()
        font.save(data)
        self.glyphs, self.order = font.getGlyphSet(), font.getGlyphOrder()
        self.hb = hb.Font(hb.Face(data.getvalue()))

    def draw(self, text, size, x, y, fill):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf)
        s, out = size / 1000, []
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            pen = SVGPathPen(self.glyphs, lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
            self.glyphs[self.order[info.codepoint]].draw(TransformPen(pen, (s, 0, 0, -s, x + pos.x_offset * s, y)))
            out.append(pen.getCommands())
            x += pos.x_advance * s
        return f'<path fill="{fill}" d="{"".join(out)}"/>'


TITLE = Face("bricolage-grotesque.woff2", 700)
BODY = Face("dm-sans.woff2", 450)


# ---------------------------------------------------------------- line helpers

def corners(points, r=9, dx=0):
    """A path through points with rounded corners. It may turn back on itself."""
    p = [(x + dx, y) for x, y in points]
    d = f"M{p[0][0]:.1f} {p[0][1]:.1f}"
    for a, b, c in zip(p, p[1:], p[2:]):
        la, lc = math.dist(a, b), math.dist(b, c)
        k = min(r, la / 2, lc / 2)
        q1 = [b[i] + (a[i] - b[i]) * k / la for i in (0, 1)]
        q2 = [b[i] + (c[i] - b[i]) * k / lc for i in (0, 1)]
        straight = abs((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])) < 1e-6
        d += f"L{b[0]:.1f} {b[1]:.1f}" if straight else f"L{q1[0]:.1f} {q1[1]:.1f}Q{b[0]:.1f} {b[1]:.1f} {q2[0]:.1f} {q2[1]:.1f}"
    return d + f"L{p[-1][0]:.1f} {p[-1][1]:.1f}"


def flow(points, dx=0, t=.5):
    """A smooth curve through points."""
    p = [(x + dx, y) for x, y in points]
    p = [p[0], *p, p[-1]]
    d = f"M{p[1][0]:.1f} {p[1][1]:.1f}"
    for a, b, c, e in zip(p, p[1:], p[2:], p[3:]):
        k = t / 3 * 2
        d += (f"C{b[0] + (c[0] - a[0]) * k / 2:.1f} {b[1] + (c[1] - a[1]) * k / 2:.1f} "
              f"{c[0] - (e[0] - b[0]) * k / 2:.1f} {c[1] - (e[1] - b[1]) * k / 2:.1f} {c[0]:.1f} {c[1]:.1f}")
    return d


def join(*parts):
    return parts[0] + "".join("L" + p[1:] for p in parts[1:])


# ---------------------------------------------------------------- drawings, centred on x = 0
# Each returns (line path from (0, 0) to (0, 200), colour patches behind it, details in front).

def patch(kind, colour, delay, **a):
    attrs = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in a.items())
    return f'<{kind} class="pop" style="animation-delay:{delay}s" fill="{colour}" {attrs}/>'


def nexcord(c):
    line = lambda dx: corners([(0, 0), (0, 40), (-78, 40), (-78, 112), (22, 112), (22, 40), (0, 40), (-78, 40), (-78, 112), (-22, 112),
                               (-22, 170), (78, 170), (78, 84), (-22, 84), (-22, 112), (-22, 170), (0, 170), (0, 200)], 10, dx)
    return line, patch("rect", c["violet"], 1.2, x=-70, y=49, width=100, height=72, rx=10) + patch("rect", c["mint"], 2.8, x=-13, y=93, width=100, height=86, rx=10), ""


def invoice(c):
    line = lambda dx: corners([(0, 0), (0, 30), (-64, 30), (-64, 176), (64, 176), (64, 30), (0, 30), (-64, 30), (-64, 58), (34, 58), (34, 86),
                               (-34, 86), (-34, 114), (34, 114), (34, 142), (0, 142), (0, 200)], 11, dx)
    return line, patch("rect", c["sun"], 1.2, x=-54, y=40, width=128, height=146, rx=11), \
        f'<g class="pop" style="animation-delay:2.8s"><circle cx="58" cy="100" r="22" fill="{c["coral"]}"/><path d="M58 89v13M58 110v.1" stroke="{c["ink"]}" stroke-width="5" stroke-linecap="round"/></g>'


def maun(c):
    left = [(0, 54), (-11, 66), (-22, 54), (-33, 66), (-46, 54), (-48, 100), (-44, 142), (-26, 166), (0, 174)]
    right = [(0, 174), (26, 166), (44, 142), (48, 100), (46, 54), (33, 66), (22, 54), (11, 66), (0, 54)]
    line = lambda dx: join(corners([(0, 0), (0, 54)], 0, dx), flow(left, dx), flow(right, dx), flow(right[::-1], dx), corners([(0, 174), (0, 200)], 0, dx))
    eyes = f'<g fill="{c["ink"]}"><circle cx="-16" cy="136" r="6"/><circle cx="16" cy="136" r="6"/><ellipse class="hush" cx="0" cy="114" rx="8" ry="7"/></g>'
    return line, patch("circle", c["violet"], 1.4, cx=16, cy=106, r=72), eyes


def ghostnet(c):
    def line(dx):
        return join(corners([(0, 0), (0, 28), (-62, 28), (-62, 52), (-92, 52), (-92, 152), (-38, 152), (-38, 52), (-62, 52), (-38, 52), (-38, 112)], 9, dx),
                    f"M{dx - 38} 112C{dx - 26} 62 {dx + 26} 62 {dx + 38} 112",
                    corners([(38, 112), (38, 52), (92, 52), (92, 152), (38, 152), (38, 112), (38, 152), (64, 152), (64, 178), (0, 178), (0, 200)], 9, dx))
    return line, patch("rect", c["coral"], 1, x=-84, y=61, width=54, height=100, rx=9) + patch("rect", c["mint"], 2.8, x=47, y=61, width=54, height=100, rx=9), ""


def forceboard(c):
    rows = [30, 65, 100, 135, 170]
    pts = [(0, 0), (0, rows[0]), (-88, rows[0])]
    for i, y in enumerate(rows[1:]):
        x = -88 if i % 2 == 0 else 88
        pts += [(x, y), (-x, y)]
    pts += [(0, 170), (0, 200)]
    cells = ""
    for i, (row, keep) in enumerate([(0, "01100"), (1, "10110"), (2, "01121"), (3, "11212")]):
        for j, on in enumerate(keep):
            if on != "0":
                cells += patch("rect", c["mint"] if on == "2" else c["violet"], round(.9 + i * .6 + j * .08, 2), x=-72 + j * 31, y=rows[row] + 8, width=20, height=20, rx=5)
    return lambda dx: corners(pts, 14, dx), cells, ""


def sifsentinel(c):
    line = lambda dx: corners([(0, 0), (0, 30), (-88, 174), (88, 174), (0, 30), (88, 174), (0, 174), (0, 200)], 13, dx)
    mark = f'<g class="pop" style="animation-delay:2.4s"><path d="M0 84v40M0 148v.1" stroke="{c["ink"]}" stroke-width="13" stroke-linecap="round"/></g>'
    return line, patch("path", c["coral"], 1.3, d="M10 52L90 182H-68Z", stroke=c["coral"], stroke_width=12, stroke_linejoin="round"), mark


def envelope(c):
    line = lambda dx: corners([(0, 0), (0, 40), (-84, 40), (-84, 156), (84, 156), (84, 40), (0, 40), (84, 40), (0, 106), (-84, 40)], 4, dx)
    return line, patch("rect", c["sun"], 1.3, x=-74, y=50, width=168, height=116, rx=9), ""


# ---------------------------------------------------------------- strips

CSS = """.ink{fill:none;stroke-linecap:round;stroke-linejoin:round}
.pop{transform-box:fill-box;transform-origin:center;animation:pop 7s infinite}
.hush{transform-box:fill-box;transform-origin:center;animation:hush 7s infinite}
@keyframes pop{0%{transform:none}4%{transform:scale(1.1)}9%{transform:scale(.97)}13%,100%{transform:none}}
@keyframes hush{0%,8%,16%,24%,32%{transform:none}4%,12%,20%,28%,38%,92%{transform:scaleY(.25)}100%{transform:none}}
"""
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.ball{display:none}}"


def save(name, theme, h, title, body, css=""):
    (OUT / f"{name}-{theme}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img">'
        f"<title>{escape(title)}</title><style>{CSS}{css}{STILL}</style>{body}</svg>\n")


def ball(path, travel, rest, begin=0):
    """Rolls along the line, then waits out of sight until the next loop."""
    total = travel + rest
    k = travel / total
    return (f'<g class="ball" opacity="0"><circle r="13" fill="{BALL}"/>'
            f'<animateMotion path="{path}" dur="{total}s" begin="{begin}s" repeatCount="indefinite" calcMode="linear" keyPoints="0;1;1" keyTimes="0;{k:.3f};1"/>'
            f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{k:.3f};{min(k + .01, .999):.3f};1" dur="{total}s" begin="{begin}s" repeatCount="indefinite"/></g>')


# "Manish" written without lifting the pen, then underlined and led off down the page.
NAME = (
    "M58 192C66 150 76 46 96 46C112 46 112 176 128 176C144 176 144 46 162 46C182 46 174 192 204 192"  # M
    "C228 192 236 110 278 108C296 107 308 114 313 124C304 112 292 107 278 108C250 110 240 134 242 156"  # a
    "C244 180 258 192 274 192C298 192 312 164 315 114C311 150 312 192 336 192"
    "C352 192 361 150 365 110C366 130 365 170 365 192C366 160 376 108 404 108C434 108 416 192 448 192"  # n
    "C466 192 474 150 479 110C478 150 474 192 502 192"  # i
    "C524 192 538 140 550 104C552 134 592 148 584 174C577 196 546 197 532 184C560 202 600 184 616 160"  # s
    "C640 120 666 72 664 42C661 16 642 24 640 60C638 100 638 150 638 192C641 150 652 108 678 108C706 108 690 192 724 192"  # h
    "C756 192 808 172 808 206C808 232 772 240 720 240L250 240C206 240 190 254 190 284"
)


def hero(theme, c):
    height = 330
    path = NAME + f"L{LEFT} {height}"
    body = (f'<path class="ink write" pathLength="1" d="{path}" stroke="{c["ink"]}" stroke-width="{LINE}"/>'
            f'<circle class="dot" cx="480" cy="70" r="13" fill="{BALL}"/>'
            + BODY.draw("I build things, break things, learn new things,", 23, 232, 283, c["soft"])
            + BODY.draw("and occasionally make something cool.", 23, 232, 313, c["soft"]))
    css = """.write{stroke-dasharray:1;animation:write 3.4s cubic-bezier(.45,.1,.3,1) backwards}
.dot{animation:dot 7s 3s infinite}
@keyframes write{from{stroke-dashoffset:.999}}
@keyframes dot{0%,14%,100%{transform:none}4%{transform:translateY(-34px)}8%{transform:none}11%{transform:translateY(-10px)}}
"""
    save("line-name", theme, height, "Manish. I build things, break things, learn new things, and occasionally make something cool.", body, css)


def strip(theme, c, i, slug, scene, title, lines):
    height, last = 264, slug == "hello"
    here, there = (LEFT, RIGHT) if i % 2 == 0 else (RIGHT, LEFT)
    line, back, front = scene(c)
    path = line(here)
    if not last:
        s = 1 if there > here else -1
        path += f"L{here} 212Q{here} 232 {here + 20 * s} 232L{there - 20 * s} 232Q{there} 232 {there} 252L{there} {height}"
    tx = 340 if here == LEFT else 40
    words = TITLE.draw(title, 46, tx, 92, c["ink"])
    for k, text in enumerate(lines):
        words += BODY.draw(text, 25, tx, 134 + k * 33, c["soft"])
    body = (f'<g transform="translate({here})">{back}</g><path class="ink" d="{path}" stroke="{c["ink"]}" stroke-width="{LINE}"/>'
            f'<g transform="translate({here})" fill="none">{front}</g>{ball(path, 4.6, 2.4)}{words}')
    save(f"line-{slug}", theme, 200 if last else height, f"{title}. {' '.join(lines)}", body)


STRIPS = [
    ("nexcord", nexcord, "NexCord", ["Finds clashing event bookings and", "fixes them once you approve."]),
    ("invoice", invoice, "Invoice Reviewer", ["Catches the wrong price before", "anyone pays the bill."]),
    ("maun", maun, "Maun", ["A Hindi voice game. Stay silent", "while the ghost tells his tales."]),
    ("ghostnet", ghostnet, "GHOSTNET", ["Passes reports from phone to", "phone when there’s no signal."]),
    ("forceboard", forceboard, "Forceboard", ["Fills in your Codeforces practice,", "one solve at a time."]),
    ("sifsentinel", sifsentinel, "SIFSentinel", ["Spots the near misses that could", "have been serious injuries."]),
    ("hello", envelope, "Say hello", ["About machine learning, agents, or", "an idea you can’t stop thinking about."]),
]

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for theme, c in THEMES.items():
        hero(theme, c)
        for i, item in enumerate(STRIPS):
            strip(theme, c, i, *item)
