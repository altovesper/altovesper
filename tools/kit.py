"""Shared design tokens, font embedding and SVG helpers for the profile assets."""
import base64
import html
import io
import os
import random
import re

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
ASSETS = os.path.join(os.path.dirname(HERE), "assets")

# ---- colour ----------------------------------------------------------------
INK = "#0c0e1b"        # panel background
INK2 = "#11142a"       # raised surface
LINE = "#ece4d2"       # hairlines use this at low opacity
CREAM = "#ece4d2"
SOFT = "#b4afc4"
MUTED = "#7d7993"
AMBER = "#e9b864"

# one colour per discipline, used everywhere the discipline appears
GAME = "#e48c6e"
DESIGN = "#e2b257"
CODE = "#8fc79c"
SOUND = "#a9a2e0"
DISC = {"game": GAME, "design": DESIGN, "code": CODE, "sound": SOUND}

# ---- fonts -----------------------------------------------------------------
# family name -> (file, variable-axis pins or None)
FAMILIES = {
    "AVDisplay": ("fraunces-latin-full-normal.woff2", {"opsz": 144, "wght": 330, "SOFT": 40, "WONK": 0}),
    "AVDisplayIt": ("fraunces-latin-full-italic.woff2", {"opsz": 72, "wght": 320, "SOFT": 60, "WONK": 1}),
    "AVHead": ("fraunces-latin-full-normal.woff2", {"opsz": 36, "wght": 420, "SOFT": 30, "WONK": 0}),
    "AVSans": ("line-seed-jp-400.woff2", None),
    "AVSansB": ("line-seed-jp-700.woff2", None),
    "AVMono": ("ibm-plex-mono-latin-400-normal.woff2", None),
    "AVMonoM": ("ibm-plex-mono-latin-500-normal.woff2", None),
}
_cache = {}


def _base(name):
    if name not in _cache:
        fn, pins = FAMILIES[name]
        f = TTFont(os.path.join(FONTS, fn))
        if pins:
            f = instancer.instantiateVariableFont(f, pins)
        buf = io.BytesIO()
        f.flavor = None
        f.save(buf)
        _cache[name] = buf.getvalue()
    return _cache[name]


def font_face(name, chars):
    f = TTFont(io.BytesIO(_base(name)))
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga", "calt", "tnum", "lnum"]
    opts.name_IDs = []
    opts.notdef_outline = True
    s = subset.Subsetter(opts)
    s.populate(text=chars + " ")
    s.subset(f)
    buf = io.BytesIO()
    f.flavor = "woff2"
    f.save(buf)
    b64 = base64.b64encode(buf.getvalue()).decode()
    return f"@font-face{{font-family:{name};src:url(data:font/woff2;base64,{b64}) format('woff2')}}"


def embed_fonts(svg):
    texts = re.findall(r"<text\b[^>]*>(.*?)</text>", svg, re.S)
    chars = "".join(sorted(set(html.unescape(re.sub(r"<[^>]+>", "", "".join(texts))))))
    faces = [font_face(n, chars) for n in FAMILIES if re.search(rf"\b{n}\b", svg)]
    return svg.replace("/*FONTS*/", "".join(faces), 1)


# ---- css shared by every asset ----------------------------------------------
BASE_CSS = """
/*FONTS*/
.disp{font-family:AVDisplay,Georgia,serif}
.it{font-family:AVDisplayIt,Georgia,serif;font-style:italic}
.head{font-family:AVHead,Georgia,serif}
.sans{font-family:AVSans,'Segoe UI',Helvetica,Arial,sans-serif}
.sansb{font-family:AVSansB,'Segoe UI',Helvetica,Arial,sans-serif;font-weight:700}
.mono{font-family:AVMono,Consolas,'Courier New',monospace}
.monom{font-family:AVMonoM,Consolas,'Courier New',monospace;font-weight:500}
.in{animation:in 1s cubic-bezier(.2,.7,.2,1) both}
@keyframes in{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
"""


def svg(w, h, title, desc, body, css="", defs=""):
    s = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-labelledby="t d"><title id="t">{html.escape(title)}</title>'
        f'<desc id="d">{html.escape(desc)}</desc><defs>{defs}<style>{BASE_CSS}{css}</style></defs>{body}</svg>'
    )
    return embed_fonts(s)


def save(name, content):
    os.makedirs(ASSETS, exist_ok=True)
    path = os.path.join(ASSETS, name)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
    return path


# ---- small drawing helpers ---------------------------------------------------
GRAIN = (
    '<filter id="grain" x="0" y="0" width="100%" height="100%">'
    '<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/>'
    '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .055 0"/></filter>'
)


def panel(w, h, stars=0, seed=1, avoid=()):
    """Flat ink panel with hairline border, film grain and a few faint stars."""
    out = [
        f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="4" fill="{INK}"/>',
        f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="4" filter="url(#grain)"/>',
    ]
    rnd = random.Random(seed)
    n = 0
    while n < stars:
        x, y = rnd.uniform(10, w - 10), rnd.uniform(8, h - 8)
        if any(a <= x <= c and b <= y <= d for a, b, c, d in avoid):
            continue
        dur = rnd.uniform(3, 9)
        out.append(
            f'<circle class="pst" style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.uniform(0, dur):.1f}s" '
            f'cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice([.6, .8, 1.1])}" fill="{CREAM}"/>'
        )
        n += 1
    out.append(f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="4" fill="none" stroke="{CREAM}" stroke-opacity=".13"/>')
    return "".join(out)


PANEL_CSS = ".pst{animation:pst 6s ease-in-out infinite}@keyframes pst{0%,100%{opacity:.06}50%{opacity:.45}}"


def esc(t):
    return html.escape(t, quote=False)


_metrics = {}


def text_width(family, text, size, spacing=0.0):
    """Advance width of text in px, read from the real font."""
    if family not in _metrics:
        f = TTFont(io.BytesIO(_base(family)))
        _metrics[family] = (f.getBestCmap(), f["hmtx"].metrics, f["head"].unitsPerEm)
    cmap, hmtx, upm = _metrics[family]
    units = sum(hmtx[cmap.get(ord(c), cmap.get(32))][0] for c in text)
    return units / upm * size + spacing * len(text)


def wrap(family, words, size, width, sep=" "):
    """Greedy wrap of a list of words into lines no wider than width."""
    lines, cur = [], ""
    for w in words:
        trial = (cur + sep + w) if cur else w
        if cur and text_width(family, trial, size) > width:
            lines.append(cur)
            cur = w
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def header(num, title, caption, w=900):
    """Section header row used at the top of every panel."""
    return (
        f'<text class="monom" x="32" y="47" font-size="13" letter-spacing="2" fill="{AMBER}">{num}</text>'
        f'<text class="head" x="64" y="50" font-size="27" fill="{CREAM}">{esc(title)}</text>'
        f'<text class="mono" x="{w-32}" y="46" text-anchor="end" font-size="11.5" letter-spacing="2.4" fill="{MUTED}">{esc(caption)}</text>'
        f'<line x1="32" y1="72" x2="{w-32}" y2="72" stroke="{CREAM}" stroke-opacity=".12"/>'
        f'<rect y="71" width="120" height="2" fill="url(#sweep)"><animate attributeName="x" values="-120;{w}" dur="7s" repeatCount="indefinite"/></rect>'
    )


SWEEP = (f'<linearGradient id="sweep" x1="0" x2="1"><stop offset="0" stop-color="{AMBER}" stop-opacity="0"/>'
         f'<stop offset=".5" stop-color="{AMBER}" stop-opacity=".85"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></linearGradient>')
