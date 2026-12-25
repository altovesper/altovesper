"""Content panels below the hero: figures, selected work, workbench, tools, dial and footer."""
import math
import random

from kit import (AMBER, CODE, CREAM, DESIGN, GAME, GRAIN, MUTED, PANEL_CSS, SOFT, SOUND, SWEEP, esc, header, panel,
                 save, svg, text_width, wrap)

DEFS = GRAIN + SWEEP
W = 900

# ------------------------------------------------------------------ figures
PRACTICE = [
    ("game", GAME, 8, "years making games", ["Unreal · Unity · Godot", "Roblox · Pixel Game Maker"]),
    ("design", DESIGN, 5, "years in illustration", ["Clip Studio Paint", "Illustrator · Blender"]),
    ("code", CODE, 7, "years writing code", ["TypeScript · C# · Dart", "Rust · Python · C++"]),
    ("sound", SOUND, 2, "years shaping sound", ["Audition · Cakewalk", "GoldWave"]),
]


def figures():
    h = 420
    body = panel(W, h, 16, 3, [(20, 80, 880, 400)]) + header("01", "Time on the clock", "YEARS IN EACH PRACTICE")
    colw = (W - 64) / 4
    size, L = 92, 112
    zero_w = text_width("AVDisplay", "0", size)
    css = []
    for i, (key, col, yrs, label, tools) in enumerate(PRACTICE):
        x = 32 + i * colw
        if i:
            body += f'<line x1="{x-14:.0f}" y1="98" x2="{x-14:.0f}" y2="262" stroke="{CREAM}" stroke-opacity=".1"/>'
        base = 186
        digits = "".join(f'<text class="disp" x="{x+zero_w:.1f}" y="{base+d*L}" font-size="{size}" fill="{col}">{d}</text>'
                         for d in range(yrs + 1))
        body += (f'<clipPath id="c{i}"><rect x="{x+zero_w-4:.1f}" y="{base-80}" width="{zero_w+12:.1f}" height="100"/></clipPath>'
                 f'<text class="disp" x="{x:.1f}" y="{base}" font-size="{size}" fill="{col}" opacity=".38">0</text>'
                 f'<g clip-path="url(#c{i})"><g class="odo" style="--d:-{yrs*L}px;animation-delay:{.25+i*.18:.2f}s">{digits}</g></g>'
                 f'<text class="sans" x="{x+2:.1f}" y="220" font-size="15.5" fill="{CREAM}">{label}</text>')
        for j, t in enumerate(tools):
            body += f'<text class="mono" x="{x+2:.1f}" y="{244+j*17}" font-size="11.5" letter-spacing=".4" fill="{SOFT}">{esc(t)}</text>'
    # timeline: when each practice started, on one shared axis
    y0, x0, x1 = 300, 32, W - 32
    now = 2026.97
    X = lambda yr: x0 + (yr - 2018) / (2027 - 2018) * (x1 - x0)
    for yr in range(2018, 2028):
        body += (f'<line x1="{X(yr):.1f}" y1="{y0-6}" x2="{X(yr):.1f}" y2="{y0+74}" stroke="{CREAM}" stroke-opacity=".07"/>'
                 f'<text class="mono" x="{X(yr):.1f}" y="{y0+94}" text-anchor="middle" font-size="11" fill="{MUTED}">{yr}</text>')
    for i, (key, col, yrs, label, _) in enumerate(PRACTICE):
        y = y0 + 6 + i * 18
        xs, xe = X(now - yrs), X(now)
        body += (f'<text class="mono" x="{xs-10:.1f}" y="{y+4}" text-anchor="end" font-size="10.5" letter-spacing="1.5" fill="{col}">'
                 f'{key.upper()}</text>'
                 f'<line class="bar" pathLength="1" style="animation-delay:{.6+i*.2:.1f}s" x1="{xs:.1f}" y1="{y}" x2="{xe:.1f}" y2="{y}" '
                 f'stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
                 f'<circle cx="{xs:.1f}" cy="{y}" r="3.5" fill="{col}"/>')
    xn = X(now)
    body += (f'<line x1="{xn:.1f}" y1="{y0-10}" x2="{xn:.1f}" y2="{y0+76}" stroke="{AMBER}" stroke-opacity=".6" stroke-dasharray="2 4"/>'
             f'<circle class="now" cx="{xn:.1f}" cy="{y0-12}" r="4" fill="{AMBER}"/>'
             f'<text class="mono" x="{xn-10:.1f}" y="{y0-8}" text-anchor="end" font-size="10.5" letter-spacing="2" fill="{AMBER}">NOW</text>')
    css.append(".odo{animation:odo 2.2s cubic-bezier(.16,.84,.24,1) both}@keyframes odo{from{transform:translateY(0)}to{transform:translateY(var(--d))}}"
               ".bar{stroke-dasharray:1;stroke-dashoffset:1;animation:bar 1.6s cubic-bezier(.3,.7,.2,1) forwards}@keyframes bar{to{stroke-dashoffset:0}}"
               ".now{animation:now 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}"
               "@keyframes now{0%,100%{opacity:.5;transform:scale(.8)}50%{opacity:1;transform:scale(1.25)}}")
    save("figures.svg", svg(W, h, "Time on the clock",
                            "Years in each practice: 8 years making games, 5 years drawing and designing, 4 years writing software, "
                            "2 years shaping sound, with a timeline showing all four running in parallel up to now.",
                            body, PANEL_CSS + "".join(css), DEFS))


# ------------------------------------------------------------------ selected work
# ranked: favourite first. Tessera gets the wide card (featured()), the rest share the grid.
WORK = [
    dict(slug="mercu", n="02", title="Mercu", tag=[("CODE", CODE), ("ML · WEB · PWA", SOFT)],
         desc="Calibrated safe-to-sail windows for small fishing boats, per harbour and per hour.",
         stack="Python · LightGBM · Polars · FastAPI", status=("LIVE", CODE), motif="lighthouse"),
    dict(slug="shadowstring", n="03", title="Shadowstring", tag=[("GAME", GAME), ("BROWSER · DESKTOP", SOFT)],
         desc="A shadow-puppet metroidvania you can play in the browser. First forest and first boss are in.",
         stack="C++ · raylib · WebAssembly", status=("PLAYABLE SLICE", AMBER), motif="lamp"),
    dict(slug="santrilink", n="04", title="SantriLink", tag=[("CODE", CODE), ("DESIGN", DESIGN), ("WEB · PWA", SOFT)],
         desc="Night-duty rosters that explain themselves and signed QR leave passes for boarding schools.",
         stack="Go · templ · htmx · Postgres RLS", status=("LIVE", CODE), motif="star"),
    dict(slug="nawala", n="05", title="Nawala", tag=[("CODE", CODE), ("WEB · CLI · API", SOFT)],
         desc="Javanese, Sundanese and Balinese script engine that flags doubt instead of guessing.",
         stack="Rust · WebAssembly · Tesseract · axum", status=("LIVE", CODE), motif="script"),
    dict(slug="extract", n="06", title="ExTract", tag=[("CODE", CODE), ("TEAM · WEB · MOBILE", SOFT)],
         desc="Expense and reimbursement platform with AI receipt OCR and role-based approvals.",
         stack=".NET · Python · Next.js · Flutter", status=("LIVE", CODE), motif="receipt"),
    dict(slug="akurat", n="07", title="AKURAT", tag=[("CODE", CODE), ("WEB · EDUCATION", SOFT)],
         desc="Adaptive chemistry assessment built on Multistage Adaptive Testing.",
         stack="Next.js · TypeScript · PostgreSQL · Vitest", status=("LIVE", CODE), motif="tree"),
    dict(slug="jajanin", n="08", title="Jajanin", tag=[("CODE", CODE), ("DESIGN", DESIGN), ("WEB · MOBILE", SOFT)],
         desc="School canteen ordering by break slot, paid in school coins kept on a ledger.",
         stack="Next.js · Expo · Postgres · Drizzle", status=("LIVE", CODE), motif="phone"),
    dict(slug="scripta", n="09", title="Scripta", tag=[("DESIGN", DESIGN), ("CODE", CODE), ("MOTION", SOFT)],
         desc="Studio site with an anime, poster-like look and fluid motion.",
         stack="TypeScript · Vite · GSAP · Figma", status=("REDESIGNING", AMBER), motif="brush"),
]

LIME = "#c9ec6a"


def motif(kind, x, y):
    """Small animated line illustration in the card's top-right corner (centred at x, y)."""
    s = f'<g transform="translate({x} {y})" fill="none" stroke="{CREAM}" stroke-opacity=".75" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">'
    if kind == "receipt":
        s += ('<path d="M-26 -40 H26 V36 L19 31 L12 36 L5 31 L-2 36 L-9 31 L-16 36 L-23 31 L-26 34Z"/>'
              '<path d="M-17 -27 H10 M-17 -17 H17 M-17 -7 H4 M-17 3 H14 M-17 13 H8" stroke-opacity=".45"/>'
              f'<rect class="scan" x="-32" y="-40" width="64" height="2" fill="{CODE}" stroke="none"/>')
    elif kind == "tree":
        nodes = [(0, -36), (-26, -4), (0, -4), (26, -4), (-34, 30), (-12, 30), (12, 30), (34, 30)]
        edges = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 5), (2, 6), (3, 6), (3, 7)]
        for a, b in edges:
            s += f'<path d="M{nodes[a][0]} {nodes[a][1]} L{nodes[b][0]} {nodes[b][1]}" stroke-opacity=".3"/>'
        for nx, ny in nodes:
            s += f'<circle cx="{nx}" cy="{ny}" r="4.5" fill="#0c0e1b"/>'
        s += (f'<path d="M0 -36 L0 -4 L12 30" stroke="{CODE}" stroke-width="2" class="route" pathLength="1"/>'
              f'<circle r="3.5" fill="{CODE}" stroke="none"><animateMotion dur="3.6s" repeatCount="indefinite" '
              f'keyPoints="0;1;1" keyTimes="0;.6;1" calcMode="linear" path="M0 -36 L0 -4 L12 30"/></circle>')
    elif kind == "lamp":
        s += (f'<path d="M-6 -38 L6 -38 L3 -30 L-3 -30Z" fill="{GAME}" stroke="none" opacity=".9"/>'
              f'<path class="fl" d="M0 -40 C-4 -45 -3 -52 0 -58 C3 -52 4 -45 0 -40Z" fill="#ffc46b" stroke="none"/>'
              f'<path d="M-5 -30 L-48 38 H48 L5 -30Z" fill="{GAME}" fill-opacity=".08" stroke="none" class="cone"/>'
              f'<g class="puppet" fill="#05060f" stroke="none"><ellipse cx="0" cy="4" rx="6" ry="7"/>'
              f'<path d="M-4 9 C-10 20 -6 30 -8 38 H8 C6 30 10 20 4 9Z"/>'
              f'<path d="M-4 14 C-14 18 -20 10 -24 2" stroke="#05060f" stroke-width="2" fill="none"/>'
              f'<path d="M4 14 C14 22 18 30 22 36" stroke="#05060f" stroke-width="2" fill="none"/></g>'
              f'<path d="M-48 38 H48" stroke-opacity=".4"/>')
    elif kind == "script":
        sy = ["ha", "na", "ca", "ra", "ka"]
        for i, t in enumerate(sy):
            s += (f'<text class="it syl" style="animation-delay:{i*1.6}s" x="0" y="8" text-anchor="middle" font-size="40" '
                  f'fill="{CREAM}" stroke="none">{t}</text>')
        s += f'<path d="M-30 22 H30" stroke="{CODE}" stroke-width="1.6"/><path class="caret" d="M34 -18 V18" stroke="{CODE}"/>'
    elif kind == "phone":
        s += ('<rect x="-22" y="-42" width="44" height="82" rx="7"/><path d="M-6 -36 H6" stroke-opacity=".5"/>'
              f'<circle cx="0" cy="-4" r="15" stroke-opacity=".2"/>'
              f'<circle class="ring" cx="0" cy="-4" r="15" stroke="{DESIGN}" stroke-width="2.4" pathLength="1" transform="rotate(-90 0 -4)"/>'
              f'<path d="M-6 -6 H6 L4 4 H-4Z" stroke-opacity=".8"/><path d="M-3 -6 C-3 -11 3 -11 3 -6" stroke-opacity=".8"/>'
              f'<path d="M-12 24 H12 M-12 30 H4" stroke-opacity=".4"/>')
    elif kind == "brush":
        s += (f'<path class="stroke1" pathLength="1" d="M-40 22 C-26 -30 -6 40 8 -10 S34 -32 40 -6" stroke="{DESIGN}" stroke-width="3.2"/>'
              f'<path class="stroke2" pathLength="1" d="M-36 34 C-10 26 14 38 38 26" stroke="{CREAM}" stroke-width="1.6"/>'
              f'<circle cx="-40" cy="22" r="3" fill="{DESIGN}" stroke="none"/><circle cx="40" cy="-6" r="3" fill="{CREAM}" stroke="none"/>')
    elif kind == "lighthouse":
        s += (f'<path class="beam" d="M0 -26 L58 -44 L58 -8Z" fill="{AMBER}" fill-opacity=".22" stroke="none"/>'
              f'<path d="M-9 24 L-6 -22 H6 L9 24Z"/><path d="M-7.5 2 H7.5 M-8.5 14 H8.5" stroke-opacity=".45"/>'
              f'<rect x="-7" y="-32" width="14" height="10" rx="1"/><path d="M-9 -32 L0 -40 L9 -32"/>'
              f'<circle cx="0" cy="-27" r="2.6" fill="{AMBER}" stroke="none"/>'
              f'<clipPath id="wclip"><rect x="-60" y="20" width="114" height="28"/></clipPath>'
              f'<g clip-path="url(#wclip)"><g class="wave">'
              f'<path d="M-60 30 q10 -6 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0" stroke="{CODE}" stroke-opacity=".7"/>'
              f'<path d="M-70 40 q10 -5 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0" stroke-opacity=".3"/></g></g>')
    elif kind == "star":
        pts = []
        for k in range(16):
            r = 30 if k % 2 == 0 else 19
            a = math.pi * k / 8 - math.pi / 2
            pts.append(f"{r*math.cos(a):.1f} {r*math.sin(a):.1f}")
        s += (f'<path d="M-36 40 V-6 A36 36 0 0 1 36 -6 V40" stroke-opacity=".35"/>'
              f'<g class="spin"><path d="M{" L".join(pts)}Z" stroke="{DESIGN}" stroke-width="1.6"/>'
              f'<rect x="-13" y="-13" width="26" height="26" stroke-opacity=".5"/>'
              f'<rect x="-13" y="-13" width="26" height="26" stroke-opacity=".5" transform="rotate(45)"/></g>'
              f'<circle cx="0" cy="0" r="3" fill="{DESIGN}" stroke="none"/>')
    return s + "</g>"


MOTIF_CSS = (
    ".beam{transform-origin:0 -27px;animation:beam 4s ease-in-out infinite alternate}@keyframes beam{from{transform:scaleX(1) rotate(-6deg)}to{transform:scaleX(-1) rotate(-6deg)}}"
    ".wave{animation:wave 3s linear infinite}@keyframes wave{from{transform:translateX(0)}to{transform:translateX(-40px)}}"
    ".spin{animation:spin 40s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
    ".scan{animation:scan 3.2s ease-in-out infinite}@keyframes scan{0%{transform:translateY(0);opacity:0}10%{opacity:1}80%{opacity:1}100%{transform:translateY(74px);opacity:0}}"
    ".route{stroke-dasharray:1;animation:route 3.6s linear infinite}@keyframes route{0%{stroke-dashoffset:1}60%,100%{stroke-dashoffset:0}}"
    ".fl{animation:flk .6s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 100%}@keyframes flk{from{transform:scale(.85,.9)}to{transform:scale(1.08,1.15)}}"
    ".cone{animation:cone 2.2s steps(6) infinite}@keyframes cone{0%,100%{opacity:1}30%{opacity:.7}60%{opacity:.9}}"
    ".puppet{animation:pup 4s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 100%}@keyframes pup{from{transform:rotate(-4deg)}to{transform:rotate(5deg) translateX(3px)}}"
    ".syl{opacity:0;animation:syl 8s ease-in-out infinite}@keyframes syl{0%{opacity:0;transform:translateY(6px)}4%,16%{opacity:1;transform:none}20%,100%{opacity:0}}"
    ".caret{animation:caret 1s steps(1) infinite}@keyframes caret{50%{opacity:0}}"
    ".ring{stroke-dasharray:1;animation:ring 5s linear infinite}@keyframes ring{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
    ".stroke1,.stroke2{stroke-dasharray:1;animation:brush 5s cubic-bezier(.6,.05,.3,1) infinite}.stroke2{animation-delay:.5s}"
    "@keyframes brush{0%{stroke-dashoffset:1}40%,70%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}"
)


def work_cards():
    w, h = 440, 250
    for i, c in enumerate(WORK):
        body = panel(w, h, 10, 30 + i, [(20, 60, 300, 240)])
        x = 28
        body += f'<text class="monom" x="28" y="40" font-size="12" letter-spacing="2" fill="{MUTED}">{c["n"]}</text>'
        x = 58
        for t, col in c["tag"]:
            body += f'<text class="mono" x="{x:.0f}" y="40" font-size="11" letter-spacing="1.8" fill="{col}">{t}</text>'
            x += text_width("AVMono", t, 11, 1.8) + 14
        body += motif(c["motif"], 372, 98 if c["motif"] == "lamp" else 82)
        body += f'<text class="head" x="28" y="128" font-size="36" fill="{CREAM}">{esc(c["title"])}</text>'
        for j, line in enumerate(wrap("AVSans", c["desc"].split(), 14.5, 384)):
            body += f'<text class="sans" x="28" y="{160+j*21}" font-size="14.5" fill="{SOFT}">{esc(line)}</text>'
        body += f'<line x1="28" y1="208" x2="{w-28}" y2="208" stroke="{CREAM}" stroke-opacity=".1"/>'
        body += f'<text class="mono" x="28" y="230" font-size="10.5" letter-spacing=".3" fill="{MUTED}">{esc(c["stack"])}</text>'
        st, sc = c["status"]
        body += f'<text class="monom" x="{w-28}" y="230" text-anchor="end" font-size="10.5" letter-spacing="1.6" fill="{sc}">{st}</text>'
        save(f"work-{c['slug']}.svg",
             svg(w, h, c["title"], f'{c["title"]}: {c["desc"]} Built with {c["stack"]}. Status: {st.lower()}.',
                 body, PANEL_CSS + MOTIF_CSS, DEFS))


def work_head():
    h = 96
    body = panel(W, h, 6, 41, [(20, 0, 880, 96)]) + header("02", "Selected work", "RANKED, FAVOURITE FIRST")
    save("work-head.svg", svg(W, h, "Selected work", "Nine selected projects, ranked from my favourite down.",
                              body, PANEL_CSS, DEFS))


# square with the seven-tile T cut out, from Tessera/docs/brand/tessera-mark-reverse.svg
TESSERA_TILES = [(8.0, 8.0), (23.5, 8.0), (8.0, 23.5), (8.0, 75.0), (23.5, 75.0), (8.0, 59.5), (75.0, 8.0), (59.5, 8.0), (75.0, 23.5), (75.0, 75.0), (59.5, 75.0), (75.0, 59.5)]
TESSERA_SQUARE = "M27.80 25.00h40.40a2.8 2.8 0 0 1 2.8 2.8v40.40a2.8 2.8 0 0 1 -2.8 2.8h-40.40a2.8 2.8 0 0 1 -2.8 -2.8v-40.40a2.8 2.8 0 0 1 2.8 -2.8zM35.60 32.50h6.80a0.6 0.6 0 0 1 0.6 0.6v6.80a0.6 0.6 0 0 1 -0.6 0.6h-6.80a0.6 0.6 0 0 1 -0.6 -0.6v-6.80a0.6 0.6 0 0 1 0.6 -0.6zM44.60 32.50h6.80a0.6 0.6 0 0 1 0.6 0.6v6.80a0.6 0.6 0 0 1 -0.6 0.6h-6.80a0.6 0.6 0 0 1 -0.6 -0.6v-6.80a0.6 0.6 0 0 1 0.6 -0.6zM53.60 32.50h6.80a0.6 0.6 0 0 1 0.6 0.6v6.80a0.6 0.6 0 0 1 -0.6 0.6h-6.80a0.6 0.6 0 0 1 -0.6 -0.6v-6.80a0.6 0.6 0 0 1 0.6 -0.6zM44.60 41.50h6.80a0.6 0.6 0 0 1 0.6 0.6v3.55a0.6 0.6 0 0 1 -0.6 0.6h-6.80a0.6 0.6 0 0 1 -0.6 -0.6v-3.55a0.6 0.6 0 0 1 0.6 -0.6zM44.60 47.25h6.80a0.6 0.6 0 0 1 0.6 0.6v3.55a0.6 0.6 0 0 1 -0.6 0.6h-6.80a0.6 0.6 0 0 1 -0.6 -0.6v-3.55a0.6 0.6 0 0 1 0.6 -0.6zM44.60 53.00h6.80a0.6 0.6 0 0 1 0.6 0.6v3.55a0.6 0.6 0 0 1 -0.6 0.6h-6.80a0.6 0.6 0 0 1 -0.6 -0.6v-3.55a0.6 0.6 0 0 1 0.6 -0.6zM44.60 58.75h6.80a0.6 0.6 0 0 1 0.6 0.6v3.55a0.6 0.6 0 0 1 -0.6 0.6h-6.80a0.6 0.6 0 0 1 -0.6 -0.6v-3.55a0.6 0.6 0 0 1 0.6 -0.6z"


def tessera_mark(ox, oy, s):
    """Tessera's official reverse mark. The twelve frame tiles settle once on load, then the
    square with its T lands; after that the mark stays still."""
    out = f'<g transform="translate({ox} {oy}) scale({s})">'
    for k, (x, y) in enumerate(TESSERA_TILES):
        out += (f'<rect class="tl" style="animation-delay:{.2+k*.07:.2f}s" x="{x}" y="{y}" width="13" height="13" rx="1.6" '
                f'fill="#E9EDF5"/>')
    out += f'<path class="sq" fill="#7D97FF" fill-rule="evenodd" d="{TESSERA_SQUARE}"/></g>'
    css = (".tl{transform-box:fill-box;transform-origin:center;animation:tl .7s cubic-bezier(.2,.8,.2,1) both}"
           "@keyframes tl{from{opacity:0;transform:translateY(-12px) rotate(-10deg) scale(.6)}to{opacity:1;transform:none}}"
           ".sq{transform-box:fill-box;transform-origin:center;animation:sq .8s 1.2s cubic-bezier(.2,.9,.3,1.2) both}"
           "@keyframes sq{from{opacity:0;transform:scale(.4)}to{opacity:1;transform:none}}"
           ".rc{animation:rc .5s 2s ease-out both}@keyframes rc{from{opacity:0}to{opacity:1}}")
    return out, css


def featured():
    """Tessera, my favourite, gets a full-width card at the top of the work section."""
    w, h = W, 330
    body = panel(w, h, 18, 77, [(20, 20, 520, 320), (560, 20, 880, 320)])
    body += f'<text class="monom" x="32" y="44" font-size="12" letter-spacing="2" fill="{MUTED}">01</text>'
    x = 62
    for t, col in [("CODE", CODE), ("DESIGN", DESIGN), ("WEB · PHONE · HR CONSOLE", SOFT)]:
        body += f'<text class="mono" x="{x:.0f}" y="44" font-size="11" letter-spacing="1.8" fill="{col}">{t}</text>'
        x += text_width("AVMono", t, 11, 1.8) + 14
    body += (f'<text class="monom" x="{w-32}" y="44" text-anchor="end" font-size="11" letter-spacing="2.4" fill="{AMBER}">MY FAVOURITE</text>'
             f'<text class="disp" x="30" y="128" font-size="66" letter-spacing="-1" fill="{CREAM}">Tessera</text>'
             f'<text class="it" x="32" y="166" font-size="23" fill="#d9d2e6">Face attendance that hands you a receipt.</text>')
    desc = ("Every check-in passes seven checks you can explain. The result, the score and the reason land on one "
            "receipt that the employee and HR read the same way, and each check-in flies from the phone into the HR mosaic as a tile.")
    for j, line in enumerate(wrap("AVSans", desc.split(), 14.5, 470)):
        body += f'<text class="sans" x="32" y="{204+j*21}" font-size="14.5" fill="{SOFT}">{esc(line)}</text>'
    body += f'<line x1="32" y1="292" x2="{w-32}" y2="292" stroke="{CREAM}" stroke-opacity=".1"/>'
    body += f'<text class="mono" x="32" y="314" font-size="10.5" letter-spacing=".3" fill="{MUTED}">Dart · Flutter · go_router · OpenStreetMap</text>'
    body += f'<text class="monom" x="{w-32}" y="314" text-anchor="end" font-size="10.5" letter-spacing="1.6" fill="{CODE}">LIVE · WEB DEMO</text>'
    mark, css = tessera_mark(598, 58, 2.1)
    body += mark
    body += (f'<text class="monom rc" x="699" y="280" text-anchor="middle" font-size="10.5" letter-spacing="2.2" fill="{LIME}">'
             'ACCEPTED · 7 OF 7 CHECKS</text>')
    save("work-tessera.svg", svg(w, h, "Tessera",
                                 "Tessera: face attendance that hands you a receipt. Every check-in passes seven explainable checks, "
                                 "and the result, score and reason land on one receipt. Built with Dart and Flutter. Status: live web demo.",
                                 body, PANEL_CSS + css, DEFS))


# ------------------------------------------------------------------ workbench
# (name, colour, note): the note is optional and sits under the name in small mono
STAGES = [
    ("SHIPPED", CODE, [("Tessera", CODE, "receipts for every check-in"), ("Mercu", CODE, "calibrated sea windows"),
                       ("SantriLink", CODE, "fair night duty, QR passes"), ("Nawala", CODE, "three scripts, one engine"),
                       ("Jajanin", CODE, "orders by break slot"), ("Inventa", CODE, "daily stock worklist"),
                       ("ExTract", CODE, "receipt OCR, with a team")]),
    ("GROWING", AMBER, [("Shadowstring", GAME, "8 of 24 rooms, 1 of 4 bosses"), ("Shadowstring", GAME, "double jump and grapple"),
                        ("Tessera", CODE, "on-device face scoring"), ("Tessera", CODE, "clock-out, leave, kiosk"),
                        ("Mercu", CODE, "official warning feed")]),
    ("REDESIGN", SOFT, [("Scripta site", DESIGN, "studio home"), ("Studia", CODE, "course summaries and drills"),
                        ("Skemify", CODE, "certificate form filler"), ("AKURAT", CODE, "exam experience pass")]),
    ("NEXT", MUTED, [("Lintang", CODE, "Indonesian star names"), ("Laras", SOUND, "gamelan, pelog and slendro"),
                     ("Canting", DESIGN, "batik pattern engine"), ("Pasar Malam", GAME, "night-market sim"),
                     ("Shadowstring OST", SOUND, "score for the next areas")]),
]


def workbench():
    step = lambda note: 44 if note else 30
    rows = max(sum(step(n) for _, _, n in s[2]) for s in STAGES)
    h = 176 + rows
    body = panel(W, h, 14, 9, [(20, 80, 880, h - 10)]) + header("03", "On the workbench", "DECEMBER 2026")
    colw = (W - 64) / 4
    for i, (name, col, items) in enumerate(STAGES):
        x = 32 + i * colw
        body += (f'<text class="monom" x="{x:.0f}" y="108" font-size="11.5" letter-spacing="2.4" fill="{col}">{name}</text>'
                 f'<text class="disp" x="{x+colw-24:.0f}" y="112" text-anchor="end" font-size="30" fill="{col}" opacity=".85">{len(items):02d}</text>'
                 f'<line x1="{x:.0f}" y1="124" x2="{x+colw-24:.0f}" y2="124" stroke="{col}" stroke-opacity=".5"/>')
        y = 152
        for j, (it, ic, note) in enumerate(items):
            body += (f'<g class="in" style="animation-delay:{.15+i*.12+j*.06:.2f}s">'
                     f'<rect x="{x:.0f}" y="{y-9}" width="6" height="6" fill="{ic}"/>'
                     f'<text class="sans" x="{x+16:.0f}" y="{y-2}" font-size="15" fill="{CREAM if i < 2 else SOFT}">{esc(it)}</text>')
            if note:
                body += f'<text class="mono" x="{x+16:.0f}" y="{y+15}" font-size="10" letter-spacing=".3" fill="{MUTED}">{esc(note)}</text>'
            body += "</g>"
            y += step(note)
    body += (f'<text class="mono" x="32" y="{h-26}" font-size="10.5" letter-spacing=".6" fill="{MUTED}">'
             'Businesses and people shown inside SCRIPTA Labs products are made up. The code, data pipelines and designs are real.</text>')
    desc = ". ".join(f"{n.capitalize()}: " + ", ".join(it + (f" ({nt})" if nt else "") for it, _, nt in items)
                     for n, _, items in STAGES)
    save("workbench.svg", svg(W, h, "On the workbench", f"Project pipeline in December 2026. {desc}.", body, PANEL_CSS, DEFS))


# ------------------------------------------------------------------ tools
TOOLS = [
    ("GAME & 3D", GAME, [("", ["Unreal Engine", "Unity", "Godot", "Roblox Studio", "Pixel Game Maker", "SketchUp"])]),
    ("VISUAL", DESIGN, [("", ["Clip Studio Paint", "Adobe Illustrator", "Blender"])]),
    ("CODE", CODE, [("LANGUAGES", ["TypeScript", "C#", "Dart", "Python", "Rust", "C++", "Java", "PHP"]),
                    ("FRAMEWORKS", ["Next.js", "ASP.NET Core", "Flutter", "Expo", "Laravel"]),
                    ("DATA & INFRA", ["PostgreSQL", "Supabase", "Firebase", "Docker", "Arch Linux", "Cloudflare"])]),
    ("SOUND", SOUND, [("", ["Adobe Audition", "Cakewalk by BandLab", "GoldWave"])]),
]


def tools():
    widths = [140, 150, 316, 176]
    cols, xs, x = [], [], 32
    for (name, col, groups), cw in zip(TOOLS, widths):
        lines = []
        for g, items in groups:
            if g:
                lines.append(("g", g))
            if g:
                for ln in wrap("AVSans", items, 15, cw - 8, sep=" · "):
                    lines.append(("t", ln))
            else:
                for it in items:
                    lines.append(("t", it))
            lines.append(("s", ""))
        cols.append((name, col, lines))
        xs.append(x)
        x += cw + 18
    rows = max(sum(22 if k == "t" else 20 if k == "g" else 8 for k, _ in c[2]) for c in cols)
    h = 130 + rows
    body = panel(W, h, 12, 15, [(20, 80, 880, h - 10)]) + header("04", "Tools of the trade", "WHAT I REACH FOR")
    for (name, col, lines), x in zip(cols, xs):
        body += (f'<rect x="{x}" y="99" width="7" height="7" fill="{col}"/>'
                 f'<text class="monom" x="{x+16}" y="106" font-size="11.5" letter-spacing="2.4" fill="{col}">{esc(name)}</text>')
        y = 136
        for k, t in lines:
            if k == "g":
                body += f'<text class="mono" x="{x}" y="{y}" font-size="10" letter-spacing="2" fill="{MUTED}">{esc(t)}</text>'
                y += 20
            elif k == "t":
                body += f'<text class="sans" x="{x}" y="{y}" font-size="15" fill="{CREAM}">{esc(t)}</text>'
                y += 22
            else:
                y += 8
    save("tools.svg", svg(W, h, "Tools of the trade",
                          "; ".join(f"{n}: " + ", ".join(i for _, it in g for i in it) for n, _, g in TOOLS),
                          body, PANEL_CSS, DEFS))


# ------------------------------------------------------------------ dial
CHANNELS = [
    (["Game", "Development"], GAME, "Worlds, systems, levels", "08 YRS"),
    (["Illustration", "& Design"], DESIGN, "Characters and identity", "05 YRS"),
    (["Code &", "Engineering"], CODE, "Web, mobile, backend", "07 YRS"),
    (["Music &", "Sound"], SOUND, "Editing, mixing, scoring", "02 YRS"),
]


def dial():
    h, T = 360, 16.0
    body = panel(W, h, 16, 21, [(20, 80, 880, 320)]) + header("05", "Tune the dial", "FOUR CHANNELS")
    y0 = 168
    sx = [32 + 105 + i * 209 for i in range(4)]
    ticks = "".join(
        f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y0+(14 if (x-32) % 40 == 0 else 7)}" stroke="{CREAM}" '
        f'stroke-opacity="{.38 if (x-32) % 40 == 0 else .16}"/>' for x in range(32, W - 31, 8))
    body += f'<line x1="32" y1="{y0}" x2="{W-32}" y2="{y0}" stroke="{CREAM}" stroke-opacity=".4"/>{ticks}'
    for i, (name, col, line, yrs) in enumerate(CHANNELS):
        x = sx[i]
        t0 = 4 * i
        kt = [0, max(t0 - .2, 0) / T, (t0 + .35) / T, (t0 + 3.1) / T, (t0 + 3.6) / T, 1]
        vals = [.35, .35, 1, 1, .35, .35]
        if i == 0:
            kt, vals = [0, 3.1 / T, 3.6 / T, 1], [1, 1, .35, .35]
        kts = ";".join(f"{k:.4f}" for k in kt)
        vs = ";".join(str(v) for v in vals)
        body += (f'<g opacity=".35"><animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="{kts}" values="{vs}"/>'
                 f'<text class="monom" x="{x}" y="{y0-40}" text-anchor="middle" font-size="11" letter-spacing="2" fill="{col}">CH {i+1:02d} · {yrs}</text>'
                 f'<rect x="{x-5}" y="{y0-17}" width="10" height="10" fill="{col}" transform="rotate(45 {x} {y0-12})"/>'
                 + "".join(f'<text class="head" x="{x}" y="{y0+54+k*25}" text-anchor="middle" font-size="22" fill="{CREAM}">{esc(n)}</text>' for k, n in enumerate(name))
                 + f'<text class="sans" x="{x}" y="{y0+110}" text-anchor="middle" font-size="14" fill="{SOFT}">{esc(line)}</text></g>')
    pairs = []
    for i, x in enumerate(sx):
        pairs += [(4 * i, x), (4 * i + 3.1, x)]
    pairs.append((T, sx[0]))
    kt = ";".join(f"{t/T:.4f}" for t, _ in pairs)
    vv = ";".join(f"{x} 0" for _, x in pairs)
    body += (f'<g><animateTransform attributeName="transform" type="translate" dur="{T}s" repeatCount="indefinite" keyTimes="{kt}" values="{vv}"/>'
             f'<circle cx="0" cy="{y0}" r="26" fill="url(#needle)"/>'
             f'<line x1="0" y1="{y0-58}" x2="0" y2="{y0+24}" stroke="{AMBER}" stroke-width="2"/>'
             f'<circle cx="0" cy="{y0-58}" r="3.5" fill="{AMBER}"/></g>')
    body += (f'<text class="mono" x="{W/2}" y="{h-24}" text-anchor="middle" font-size="10.5" letter-spacing="2" fill="{MUTED}">'
             'FOUR PRACTICES, ONE FREQUENCY</text>')
    defs = DEFS + f'<radialGradient id="needle"><stop offset="0" stop-color="{AMBER}" stop-opacity=".45"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>'
    save("dial.svg", svg(W, h, "Tune the dial",
                         "A radio dial with four channels: game development, illustration and design, code and engineering, "
                         "music and sound. The needle tunes from one to the next.", body, PANEL_CSS, defs))


# ------------------------------------------------------------------ footer with game preview


def footer():
    h = 380
    rnd = random.Random(8)
    stars = "".join(
        f'<circle class="tw" style="animation-duration:{rnd.uniform(3, 8):.1f}s;animation-delay:-{rnd.uniform(0, 8):.1f}s" '
        f'cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(0, 240):.0f}" r="{rnd.choice([.5, .7, .9, 1.2])}" fill="#fff4e0"/>'
        for _ in range(120))
    ridge1 = " ".join(f"{x},{250 - 30*math.sin(x/120) - 18*math.sin(x/47+1) - 10*abs(math.sin(x/23)):.1f}" for x in range(0, W + 11, 10))
    ridge2 = " ".join(f"{x},{290 - 14*math.sin(x/160+2) - 9*math.sin(x/61):.1f}" for x in range(0, W + 11, 10))
    fx, fy = 770, 290 - 14*math.sin(770/160+2) - 9*math.sin(770/61)

    # the screen: a glider flies a fixed line, catching the stars of a small constellation
    ox, oy, sw, sh, T = 270, 56, 360, 202, 7.0
    gy = lambda x: 96 + 30 * math.sin(x / 50) + 10 * math.sin(x / 19 + 1)
    xs = list(range(-24, sw + 28, 3))
    pts = [(x, gy(x)) for x in xs]
    cum = [0.0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        cum.append(cum[-1] + math.hypot(x1 - x0, y1 - y0))
    total = cum[-1]
    path = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    frac = lambda x: cum[min(range(len(xs)), key=lambda i: abs(xs[i] - x))] / total
    sx_ = [62, 118, 176, 236, 298]
    st = [(x, gy(x), frac(x)) for x in sx_]
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (1, 3)]
    mini_r1 = " ".join(f"{x},{150 - 12*math.sin(x/40+1) - 6*math.sin(x/17):.1f}" for x in range(0, sw + 5, 5))
    mini_r2 = " ".join(f"{x},{176 - 8*math.sin(x/55+2) - 4*math.sin(x/21):.1f}" for x in range(0, sw + 5, 5))
    rnd2 = random.Random(3)
    mini_stars = "".join(f'<circle cx="{rnd2.uniform(0, sw):.0f}" cy="{rnd2.uniform(0, 130):.0f}" r="{rnd2.choice([.4, .6, .8])}" '
                         f'fill="#fff4e0" opacity="{rnd2.uniform(.3, .8):.2f}"/>' for _ in range(60))

    def on(f, end=.93):
        return (f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" '
                f'keyTimes="0;{f:.3f};{f+.012:.3f};{end};{end+.04:.3f};1" values="0;0;1;1;0;0"/>')

    lines = ""
    for a_, b_ in edges:
        (x1, y1, f1), (x2, y2, f2) = st[a_], st[b_]
        lines += (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{CREAM}" stroke-opacity=".3" stroke-dasharray="2 4"/>'
                  f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{AMBER}" stroke-width="1.6" opacity="0">{on(max(f1, f2))}</line>')
    dots = ""
    for x, y, f in st:
        dots += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="none" stroke="{CREAM}" stroke-opacity=".45"/>'
                 f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="#fff6e6"/>'
                 f'<g opacity="0">{on(f)}<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="url(#sg)"/>'
                 f'<path d="M{x:.1f} {y-6:.1f} L{x+1.6:.1f} {y-1.6:.1f} L{x+6:.1f} {y:.1f} L{x+1.6:.1f} {y+1.6:.1f} L{x:.1f} {y+6:.1f} '
                 f'L{x-1.6:.1f} {y+1.6:.1f} L{x-6:.1f} {y:.1f} L{x-1.6:.1f} {y-1.6:.1f}Z" fill="{AMBER}"/></g>'
                 f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="none" stroke="{AMBER}" opacity="0">'
                 f'<animate attributeName="r" dur="{T}s" repeatCount="indefinite" keyTimes="0;{f:.3f};{f+.07:.3f};1" values="4;4;16;16"/>'
                 f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="0;{f:.3f};{f+.07:.3f};1" values="0;.9;0;0"/></circle>')
    lead = .22
    trail = (f'<path d="{path}" pathLength="1" fill="none" stroke="#ffe8c0" stroke-width="1.8" stroke-linecap="round" '
             f'stroke-dasharray="{lead} 2" stroke-dashoffset="{lead}">'
             f'<animate attributeName="stroke-dashoffset" dur="{T}s" repeatCount="indefinite" values="{lead};{lead-1}"/></path>')
    glider = (f'<g><animateMotion dur="{T}s" repeatCount="indefinite" rotate="auto" path="{path}"/>'
              f'<circle r="14" fill="url(#sg)"/>'
              f'<path d="M9 0 L-7 -5.5 L-4 0 L-7 5.5Z" fill="#fff4e0" stroke="{AMBER}" stroke-width=".8"/></g>')
    m0, m1 = (330, -12), (150, 210)
    ang = math.degrees(math.atan2(m1[1] - m0[1], m1[0] - m0[0]))
    meteor = (f'<line x1="{m0[0]}" y1="{m0[1]}" x2="{m1[0]}" y2="{m1[1]}" stroke="#e48c6e" stroke-width="1.1" stroke-dasharray="5 6" opacity="0">'
              f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="0;.34;.36;.40;.44;.48;.62;.66;1" '
              f'values="0;0;.8;.3;.8;.3;.4;0;0"/></line>'
              f'<g opacity="0"><animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="0;.48;.49;.6;.61;1" values="0;0;1;1;0;0"/>'
              f'<animateMotion dur="{T}s" repeatCount="indefinite" keyPoints="0;0;1;1" keyTimes="0;.48;.6;1" calcMode="linear" '
              f'path="M{m0[0]} {m0[1]} L{m1[0]} {m1[1]}"/>'
              f'<g transform="rotate({ang:.1f})"><line x1="-46" y1="0" x2="0" y2="0" stroke="url(#mt)" stroke-width="3" stroke-linecap="round"/>'
              f'<circle r="2.6" fill="#fffaf0"/></g></g>')
    screen = (
        f'<clipPath id="scr"><rect width="{sw}" height="{sh}" rx="3"/></clipPath>'
        f'<g transform="translate({ox} {oy})"><g clip-path="url(#scr)">'
        f'<rect width="{sw}" height="{sh}" fill="url(#ssky)"/>{mini_stars}'
        f'<polygon points="0,{sh} {mini_r1} {sw},{sh}" fill="#221e48"/>'
        f'<polygon points="0,{sh} {mini_r2} {sw},{sh}" fill="#0b0b1e"/>'
        f'<polyline points="{mini_r2}" fill="none" stroke="#e48c6e" stroke-opacity=".7" stroke-width="1"/>'
        f'{lines}{dots}{meteor}{trail}{glider}'
        f'<text class="monom" x="12" y="{sh-10}" font-size="8.5" letter-spacing="1.6" fill="{CREAM}" fill-opacity=".75">CANCER</text>'
        f'</g><rect width="{sw}" height="{sh}" rx="3" fill="none" stroke="{AMBER}" stroke-opacity=".55"/></g>'
    )
    body = (
        f'<rect width="{W}" height="{h}" rx="4" fill="url(#fsky)"/>{stars}'
        f'<polygon points="0,{h} {ridge1} {W},{h}" fill="#1b1838"/>'
        f'<polygon points="0,{h} {ridge2} {W},{h}" fill="#0b0c1c"/>'
        f'<circle cx="{fx}" cy="{fy-4:.1f}" r="34" fill="url(#fire)" class="fglow"/>'
        f'<path class="flame" d="M{fx-5} {fy:.1f} Q{fx} {fy-18:.1f} {fx+5} {fy:.1f}Z" fill="#ff9a48"/>'
        f'<path class="flame f2" d="M{fx-2.5} {fy:.1f} Q{fx} {fy-10:.1f} {fx+2.5} {fy:.1f}Z" fill="#ffe2a0"/>'
        f'{screen}'
        f'<text class="monom" x="{ox}" y="{oy-14}" font-size="11" letter-spacing="2.4" fill="{AMBER}">STARLINE</text>'
        f'<text class="mono" x="{ox+sw}" y="{oy-14}" text-anchor="end" font-size="11" letter-spacing="2" fill="{MUTED}">A SMALL GAME</text>'
        f'<text class="monom blink" x="{W/2}" y="{oy+sh+32}" text-anchor="middle" font-size="13" letter-spacing="5" fill="{CREAM}">CLICK TO PLAY</text>'
        f'<text class="it" x="{W/2}" y="{h-30}" text-anchor="middle" font-size="22" fill="#e6dfee">Keep looking up. Alto Vesper, signing off.</text>'
    )
    defs = (DEFS + '<linearGradient id="fsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04051a"/>'
            '<stop offset=".55" stop-color="#1d1b47"/><stop offset=".85" stop-color="#7b4467"/><stop offset="1" stop-color="#c46c69"/></linearGradient>'
            '<linearGradient id="ssky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05061c"/>'
            '<stop offset=".7" stop-color="#1e1a46"/><stop offset="1" stop-color="#4b2f5c"/></linearGradient>'
            '<linearGradient id="mt" x1="0" x2="1"><stop offset="0" stop-color="#e48c6e" stop-opacity="0"/><stop offset="1" stop-color="#fff0dc"/></linearGradient>'
            '<radialGradient id="sg"><stop offset="0" stop-color="#ffe7b0" stop-opacity=".6"/><stop offset="1" stop-color="#ffe7b0" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="fire"><stop offset="0" stop-color="#ffb35c" stop-opacity=".45"/><stop offset="1" stop-color="#ffb35c" stop-opacity="0"/></radialGradient>')
    css = (".tw{animation:tw 5s ease-in-out infinite}@keyframes tw{0%,100%{opacity:.15}50%{opacity:1}}"
           ".blink{animation:blink 1.4s steps(1) infinite}@keyframes blink{60%{opacity:.25}}"
           ".flame{transform-box:fill-box;transform-origin:50% 100%;animation:fl .5s ease-in-out infinite alternate}"
           ".f2{animation-duration:.37s}@keyframes fl{from{transform:scale(.85,.8)}to{transform:scale(1.1,1.15)}}"
           ".fglow{animation:fg 2.3s ease-in-out infinite}@keyframes fg{0%,100%{opacity:.8}50%{opacity:1}}")
    save("footer.svg", svg(W, h, "Starline, a small game",
                           "A small game screen: a paper glider flies over night mountains, catching the stars of a constellation "
                           "while a meteor falls behind it. Click to play. Keep looking up. Alto Vesper, signing off.", body, css, defs))


if __name__ == "__main__":
    figures()
    work_head()
    featured()
    work_cards()
    workbench()
    tools()
    dial()
    footer()
    print("ok")
