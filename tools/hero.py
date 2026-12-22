"""Hero banner: a living dusk sky over a camp in the mountains."""
import math
import random

from kit import AMBER, CODE, CREAM, DESIGN, GAME, SOUND, save, svg

W, H = 1200, 500
R = random.Random(2026)

# ---------------------------------------------------------------- utilities


def catmull(pts):
    """Smooth path through points (Catmull-Rom converted to cubic Bezier)."""
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d


def fractal(x0, x1, levels, rough, amp, seed):
    """Midpoint displacement profile, returns list of (x, offset)."""
    rnd = random.Random(seed)
    ys = [0.0, 0.0]
    a = amp
    for _ in range(levels):
        nxt = []
        for i in range(len(ys) - 1):
            nxt += [ys[i], (ys[i] + ys[i + 1]) / 2 + rnd.uniform(-a, a)]
        nxt.append(ys[-1])
        ys = nxt
        a *= rough
    n = len(ys) - 1
    return [(x0 + (x1 - x0) * i / n, y) for i, y in enumerate(ys)]


def ridge(base, amp, seed, env, levels=7, rough=.56, smooth=False):
    prof = fractal(-80, W + 80, levels, rough, amp, seed)
    pts = [(x, base - abs(env(x)) * (amp * .9) - y * env(x)) for x, y in prof]
    top = catmull(pts) if smooth else "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    fill = top + f" L{W+80} {H+20} L-80 {H+20}Z"
    return top, fill, pts


def hill_y(x):
    return 452 - 15 * math.sin(x / 190 + .4) - 9 * math.sin(x / 77 + 2) - 4 * math.sin(x / 29)


def hill2_y(x):
    return 418 - 20 * math.sin(x / 260 + 1.3) - 8 * math.sin(x / 91 + .5)


def pine(x, y, h, fill, cls="sway"):
    w = h * .46
    tiers = [(0, w, .52), (.26, w * .8, .48), (.5, w * .58, .44)]
    d = ""
    for off, ww, th in tiers:
        top = y - h + off * h * .55
        bot = top + h * th
        d += f"M{x:.1f} {top:.1f} L{x+ww/2:.1f} {bot:.1f} L{x-ww/2:.1f} {bot:.1f}Z"
    d += f"M{x-1.2:.1f} {y-h*.12:.1f} h2.4 v{h*.14:.1f} h-2.4Z"
    dur = R.uniform(5, 9)
    return (f'<path class="{cls}" style="animation-duration:{dur:.1f}s;animation-delay:-{R.uniform(0, dur):.1f}s" '
            f'd="{d}" fill="{fill}"/>')


# ---------------------------------------------------------------- sky


def stars():
    out = []
    text_box = (60, 110, 680, 380)
    n = 0
    while n < 230:
        x, y = R.uniform(4, W - 4), R.uniform(4, 330)
        big = R.random() < .08
        in_text = text_box[0] < x < text_box[2] and text_box[1] < y < text_box[3]
        if in_text and (big or R.random() < .7):
            continue
        r = R.uniform(1.4, 2.1) if big else R.choice([.45, .6, .75, .9, 1.1])
        kind = R.choices(["br", "fl", "off"], [6, 3, 2])[0]
        dur = R.uniform(3.5, 9.5) if kind != "off" else R.uniform(9, 17)
        style = f"animation-duration:{dur:.1f}s;animation-delay:-{R.uniform(0, dur):.1f}s"
        if big:
            q = r * 3.2
            out.append(
                f'<g class="{kind}" style="{style}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{r*3:.1f}" fill="url(#halo)"/>'
                f'<path d="M{x:.1f} {y-q:.1f} L{x+.5:.1f} {y-.5:.1f} L{x+q:.1f} {y:.1f} L{x+.5:.1f} {y+.5:.1f} '
                f'L{x:.1f} {y+q:.1f} L{x-.5:.1f} {y+.5:.1f} L{x-q:.1f} {y:.1f} L{x-.5:.1f} {y-.5:.1f}Z" fill="#fff8e8"/></g>')
        else:
            out.append(f'<circle class="{kind}" style="{style}" cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff6e4"/>')
        n += 1
    return "".join(out)


def milky_way():
    out = ['<ellipse cx="640" cy="120" rx="820" ry="46" fill="#d9dcff" opacity=".06" filter="url(#blur18)" transform="rotate(-19 640 120)"/>']
    for _ in range(360):
        t = R.random()
        x = -60 + 1340 * t + R.gauss(0, 14)
        y = 340 - 420 * t * .62 + R.gauss(0, 20)
        if 60 < x < 680 and 110 < y < 380:
            continue
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.choice([.35, .45, .55])}" fill="#fff" opacity="{R.uniform(.18, .55):.2f}"/>')
    return "".join(out)


# Cancer, true positions (J2000 RA/Dec in degrees, visual magnitude)
CANCER = {"iota": (131.17, 28.76, 4.0), "gamma": (130.82, 21.47, 4.7), "delta": (131.17, 18.15, 3.9),
          "alpha": (134.62, 11.86, 4.3), "beta": (124.13, 9.19, 3.5)}
LINKS = [("beta", "delta"), ("delta", "alpha"), ("delta", "gamma"), ("gamma", "iota")]


def cancer(cx=812, cy=168, k=8.2):
    def p(ra, dec):
        return cx - (ra - 130) * math.cos(math.radians(18)) * k, cy - (dec - 18) * k
    pts = {n: p(ra, dec) for n, (ra, dec, _) in CANCER.items()}
    out = []
    for i, (a, b) in enumerate(LINKS):
        (x1, y1), (x2, y2) = pts[a], pts[b]
        out.append(f'<path class="cl" style="animation-delay:{i*.7:.1f}s" pathLength="1" d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}"/>')
    rb = random.Random(44)
    bx, by = p(130.1, 19.67)
    for _ in range(12):
        out.append(f'<circle cx="{bx+rb.gauss(0,3.6):.1f}" cy="{by+rb.gauss(0,3.6):.1f}" r=".55" fill="#fff" opacity=".75"/>')
    for n, (x, y) in pts.items():
        m = CANCER[n][2]
        r = 2.9 - .7 * (m - 3.5)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*3.4:.1f}" fill="url(#halo)"/>'
                   f'<circle class="br" style="animation-duration:{5+r:.1f}s" cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#fff3d8"/>')
    ix, iy = pts["iota"]
    out.append(f'<text class="mono clab" x="{ix-14:.0f}" y="{iy+4:.0f}" text-anchor="end" font-size="11" letter-spacing="3" fill="{AMBER}">CANCER</text>')
    return "".join(out)


def planet():
    return ('<g transform="translate(1078 122)"><g class="float"><g transform="rotate(-16)">'
            '<ellipse rx="84" ry="15" fill="none" stroke="#e9c79a" stroke-opacity=".45" stroke-width="3.5"/>'
            '<circle r="41" fill="url(#planet)"/>'
            '<path d="M-41 0 A41 41 0 0 0 41 0" fill="url(#planetShade)" opacity=".55"/>'
            '<path d="M-84 0 A84 15 0 0 0 84 0" fill="none" stroke="#f4dcb2" stroke-opacity=".85" stroke-width="3.5"/>'
            '<ellipse rx="70" ry="12" fill="none" stroke="#e9c79a" stroke-opacity=".2" stroke-width="1.5"/>'
            '</g></g></g>'
            '<g transform="translate(1166 46)"><circle r="34" fill="url(#halo)" class="moonglow"/>'
            '<path d="M-2 -15 A15 15 0 1 0 -2 15 A11 11 0 1 1 -2 -15Z" fill="#f6eedb"/></g>')


def vesper():
    x, y = 668, 232
    rings = "".join(
        f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="#ffe2b0" stroke-width="1" opacity="0">'
        f'<animate attributeName="r" values="5;120" dur="9s" begin="{b}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;.4;0" dur="9s" begin="{b}s" repeatCount="indefinite"/></circle>'
        for b in (0, 4.5))
    return (f'{rings}<g class="vesper"><circle cx="{x}" cy="{y}" r="26" fill="url(#halo)"/>'
            f'<path d="M{x} {y-17} L{x+2.4} {y-2.4} L{x+17} {y} L{x+2.4} {y+2.4} L{x} {y+17} L{x-2.4} {y+2.4} '
            f'L{x-17} {y} L{x-2.4} {y-2.4}Z" fill="#fff6dc"/></g>')


# ---------------------------------------------------------------- meteors
RAD = (1320, -230)  # shared radiant


def meteors():
    css, out = [], []
    specs = [  # x, y, size, period, delay
        (980, 30, "s", 7.3, 1.1), (1100, 92, "m", 11.9, 4.0), (830, 18, "s", 13.7, 8.2),
        (700, 52, "m", 17.3, 2.6), (1040, 150, "l", 19.1, 12.4), (560, 30, "s", 23.3, 6.9),
        (900, 70, "s", 29.9, 17.5), (760, 110, "m", 31.7, 23.1), (1150, 40, "x", 41.3, 9.0),
        (640, 14, "x", 53.9, 33.0), (1000, 120, "s", 37.1, 27.7), (480, 70, "m", 43.7, 39.2),
    ]
    size = {"s": (70, 1.1, 230), "m": (115, 1.7, 290), "l": (180, 2.4, 360), "x": (290, 3.4, 430)}
    for i, (x, y, s, T, dl) in enumerate(specs):
        ln, w, dist = size[s]
        ang = math.degrees(math.atan2(y - RAD[1], x - RAD[0]))
        fly = (1.05 if s in "sm" else 1.6) / T * 100
        a, b, c = .4 / T * 100, fly * .7, fly
        css.append(
            f"@keyframes m{i}{{0%{{transform:translateX(0) scaleX(.25);opacity:0}}"
            f"{a:.2f}%{{opacity:1;transform:translateX({dist*.06:.0f}px) scaleX(1)}}"
            f"{b:.2f}%{{opacity:1}}{c:.2f}%{{transform:translateX({dist}px) scaleX(.15);opacity:0}}"
            f"100%{{transform:translateX({dist}px) scaleX(.15);opacity:0}}}}"
            f".m{i}{{animation:m{i} {T}s linear infinite;animation-delay:{dl}s;opacity:0}}")
        flash = ""
        if s == "x":
            css.append(
                f"@keyframes f{i}{{0%,{c-1.2:.2f}%{{opacity:0;transform:scale(.2)}}{c-.6:.2f}%{{opacity:.95;transform:scale(1)}}"
                f"{c+2.5:.2f}%,100%{{opacity:0;transform:scale(2.2)}}}}"
                f".f{i}{{animation:f{i} {T}s ease-out infinite;animation-delay:{dl}s;transform-box:fill-box;transform-origin:center;opacity:0}}"
                f"@keyframes s{i}{{0%,{c-1.4:.2f}%{{opacity:0}}{c-.6:.2f}%{{opacity:.07}}{c+3:.2f}%,100%{{opacity:0}}}}"
                f".s{i}{{animation:s{i} {T}s ease-out infinite;animation-delay:{dl}s;opacity:0}}")
            flash = f'<circle class="f{i}" r="9" fill="url(#flash)"/>'
            out.append(f'<rect class="s{i}" width="{W}" height="{H}" fill="#cfe0ff"/>')
        out.append(
            f'<g transform="translate({x} {y}) rotate({ang:.1f})"><g class="m{i}">'
            f'<path d="M0 {-w*2.2:.1f} L{-ln*.85:.0f} 0 L0 {w*2.2:.1f}Z" fill="url(#tailGlow)" opacity=".5"/>'
            f'<path d="M0 {-w/2:.2f} L{-ln} 0 L0 {w/2:.2f}Z" fill="url(#tail)"/>'
            f'<circle r="{w*2.6:.1f}" fill="#cfe0ff" opacity=".22"/><circle r="{w*.85:.2f}" fill="#fff"/>{flash}</g></g>')
    return "".join(out), "".join(css)


# ---------------------------------------------------------------- land


def land():
    out = []
    ramp = lambda x, a, b: min(1, max(0, (x - a) / (b - a)))
    env_vfar = lambda x: .35 + .65 * ramp(x, 250, 900)
    env_far = lambda x: .3 + .7 * ramp(x, 420, 860)
    env_mid = lambda x: .4 + .6 * ramp(x, 250, 700)
    t0, f0, _ = ridge(318, 72, 3, env_vfar, levels=7, rough=.6)
    t1, f1, _ = ridge(352, 116, 7, env_far, levels=7, rough=.58)
    t2, f2, _ = ridge(396, 70, 21, env_mid, levels=6, rough=.52, smooth=True)
    out.append(f'<g class="cam" style="--a:6px"><path d="{f0}" fill="#3a3264" opacity=".85"/>'
               f'<path d="{t0}" fill="none" stroke="url(#rim)" stroke-width="1" opacity=".6"/>'
               f'<rect x="-60" y="230" width="{W+120}" height="150" fill="url(#haze)"/></g>')
    # far range with haze
    out.append(f'<g class="cam" style="--a:10px"><path d="{f1}" fill="#26234c"/>'
               f'<path d="{t1}" fill="none" stroke="url(#rim)" stroke-width="1.3"/>'
               f'<rect x="-60" y="250" width="{W+120}" height="170" fill="url(#haze)"/></g>')
    out.append(f'<g class="cam" style="--a:16px"><path d="{f2}" fill="#16152f"/>'
               f'<path d="{t2}" fill="none" stroke="url(#rim)" stroke-width="1" opacity=".7"/></g>')
    out.append('<g class="cam" style="--a:21px">'
               '<ellipse class="mist1" cx="420" cy="392" rx="420" ry="20" fill="#e3a89a" opacity=".13" filter="url(#blur14)"/>'
               '<ellipse class="mist2" cx="900" cy="404" rx="460" ry="18" fill="#a88fb9" opacity=".14" filter="url(#blur14)"/></g>')
    # second hill with small far trees
    pts = [(x, hill2_y(x)) for x in range(-80, W + 81, 20)]
    trees2 = "".join(pine(x, hill2_y(x) + 2, R.uniform(11, 21), "#121330")
                     for x in list(range(560, 760, 13)) + list(range(1000, 1200, 12)) if R.random() < .8)
    out.append(f'<g class="cam" style="--a:25px"><path d="{catmull(pts)} L{W+80} {H+20} L-80 {H+20}Z" fill="#121330"/>{trees2}</g>')
    # front hill: trees, camp, telescope
    pts = [(x, hill_y(x)) for x in range(-80, W + 81, 16)]
    f = '<g class="cam" style="--a:32px">'
    f += f'<path d="{catmull(pts)} L{W+80} {H+20} L-80 {H+20}Z" fill="#090a18"/>'
    for lo, hi, step in ((-30, 150, 17), (430, 560, 19), (1060, 1230, 16)):
        for x in range(lo, hi, step):
            if R.random() < .85:
                f += pine(x + R.uniform(-5, 5), hill_y(x) + 3, R.uniform(26, 56), "#090a18")
    f += camp(882) + telescope(300)
    f += '</g>'
    out.append(f)
    return "".join(out)


def camp(x):
    y = hill_y(x) + 1
    tx = x + 58
    ty = hill_y(tx) + 1
    sparks = "".join(
        f'<circle class="spark" style="animation-duration:{R.uniform(1.6, 3.2):.1f}s;animation-delay:-{R.uniform(0, 3):.1f}s;'
        f'--dx:{R.uniform(-10, 10):.0f}px" cx="{x+R.uniform(-3, 3):.1f}" cy="{y-10:.1f}" r="{R.choice([.8, 1, 1.3])}" fill="#ffc36b"/>'
        for _ in range(9))
    return (
        f'<circle class="fireglow" cx="{x}" cy="{y-8}" r="86" fill="url(#fire)"/>'
        f'<ellipse cx="{x}" cy="{y+1}" rx="40" ry="5" fill="#ff9d55" opacity=".16"/>'
        # tent, lit from inside
        f'<path d="M{tx-30} {ty} L{tx} {ty-40} L{tx+30} {ty}Z" fill="#0d0e20"/>'
        f'<path d="M{tx-30} {ty} L{tx} {ty-40} L{tx-6} {ty-34}Z" fill="#ff9d55" opacity=".1"/>'
        f'<path class="lantern" d="M{tx-9} {ty} L{tx} {ty-24} L{tx+9} {ty}Z" fill="#f6a85b"/>'
        f'<path d="M{tx} {ty-40} L{tx+3} {ty-46}" stroke="#0d0e20" stroke-width="2"/>'
        # logs and flames
        f'<path d="M{x-13} {y} L{x+13} {y-5} M{x-13} {y-5} L{x+13} {y}" stroke="#2b1c18" stroke-width="3.2" stroke-linecap="round"/>'
        f'<g transform="translate({x} {y-3})">'
        f'<path class="fl1" d="M0 0 C-9 -4 -7 -16 0 -27 C7 -16 9 -4 0 0Z" fill="#ff6b3d"/>'
        f'<path class="fl2" d="M0 0 C-6 -3 -5 -12 0 -20 C5 -12 6 -3 0 0Z" fill="#ffa24a"/>'
        f'<path class="fl3" d="M0 0 C-3.5 -2 -3 -7 0 -12 C3 -7 3.5 -2 0 0Z" fill="#ffe08a"/></g>'
        f'{sparks}')


def telescope(x):
    y = hill_y(x)
    ang = math.degrees(math.atan2(168 - (y - 24), 812 - x))
    return (f'<g stroke="#20223f" stroke-width="2.4" stroke-linecap="round">'
            f'<path d="M{x} {y-22} L{x-11} {y+2} M{x} {y-22} L{x+11} {y+2} M{x} {y-22} L{x+1} {y+3}"/></g>'
            f'<g transform="translate({x} {y-24}) rotate({ang:.1f})">'
            f'<rect x="-10" y="-4.5" width="56" height="9" rx="2" fill="#20223f"/>'
            f'<rect x="44" y="-6.5" width="7" height="13" rx="1.5" fill="#2c2f55"/>'
            f'<rect x="-15" y="-2.5" width="7" height="5" rx="1" fill="#2c2f55"/></g>')


def fireflies():
    out = []
    for _ in range(14):
        x, y = R.uniform(120, 1150), R.uniform(380, 470)
        if 820 < x < 960:
            continue
        rx, ry = R.uniform(12, 30), R.uniform(6, 16)
        d = (f"M0 0 C{rx} {-ry} {rx*2} {ry} {rx} {ry*1.5} C0 {ry*2} {-rx} {ry} {-rx*.6} {ry*.2} C{-rx*.4} {-ry*.6} {-rx*.2} {-ry*.2} 0 0Z")
        dur = R.uniform(7, 13)
        bl = R.uniform(2.5, 5)
        out.append(
            f'<g transform="translate({x:.0f} {y:.0f})"><g><animateMotion dur="{dur:.1f}s" repeatCount="indefinite" path="{d}"/>'
            f'<circle r="6" fill="url(#firefly)" opacity="0"><animate attributeName="opacity" values="0;0;.9;0" keyTimes="0;.45;.7;1" '
            f'dur="{bl:.1f}s" begin="-{R.uniform(0, bl):.1f}s" repeatCount="indefinite"/></circle></g></g>')
    return "".join(out)


# ---------------------------------------------------------------- text


def title_block():
    disc = [("GAME", "08", GAME), ("DESIGN", "05", DESIGN), ("CODE", "07", CODE), ("SOUND", "02", SOUND)]
    row, x = "", 86
    for i, (n, yrs, c) in enumerate(disc):
        row += (f'<g class="in" style="animation-delay:{1.25+i*.12:.2f}s"><rect x="{x}" y="356" width="7" height="7" fill="{c}"/>'
                f'<text class="mono" x="{x+15}" y="364" font-size="14" letter-spacing="2" fill="{CREAM}">{n}'
                f'<tspan fill="{c}" dx="7">{yrs}Y</tspan></text></g>')
        x += 15 + (len(n) + 4) * 9.4 + 30
    return (
        '<rect width="760" height="500" fill="url(#scrim)"/>'
        f'<text class="mono in" style="animation-delay:.15s" x="86" y="146" font-size="14" letter-spacing="4.6" fill="{AMBER}">'
        'DESIGNER · DEVELOPER · VISUAL STORYTELLER</text>'
        f'<text class="disp in" style="animation-delay:.3s" x="80" y="236" font-size="96" letter-spacing="-1.5" fill="{CREAM}">Alto Vesper</text>'
        '<path class="draw" pathLength="1" d="M88 262 C150 256 210 266 290 259 S420 252 520 258 C540 259 556 256 566 253" '
        'fill="none" stroke="#dc8f8a" stroke-width="2.6" stroke-linecap="round"/>'
        f'<text class="it in" style="animation-delay:.75s" x="86" y="310" font-size="27" fill="#d9d2e6">'
        'Creating is drawing, erasing, and drawing again.</text>'
        f'{row}')


# ---------------------------------------------------------------- assemble

DEFS = """
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#04051a"/><stop offset=".3" stop-color="#0a0f2e"/><stop offset=".52" stop-color="#1b1b46"/>
 <stop offset=".67" stop-color="#3a2959"/><stop offset=".8" stop-color="#7b4467"/><stop offset=".91" stop-color="#c46c69"/>
 <stop offset="1" stop-color="#ec9f6a"/></linearGradient>
<radialGradient id="dusk" cx=".55" cy="1" r=".6"><stop offset="0" stop-color="#ffc58c" stop-opacity=".55"/>
 <stop offset="1" stop-color="#ffc58c" stop-opacity="0"/></radialGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#fff1cf" stop-opacity=".6"/><stop offset="1" stop-color="#fff1cf" stop-opacity="0"/></radialGradient>
<radialGradient id="flash"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".3" stop-color="#dfe9ff" stop-opacity=".8"/>
 <stop offset="1" stop-color="#9fbcff" stop-opacity="0"/></radialGradient>
<radialGradient id="fire"><stop offset="0" stop-color="#ffb066" stop-opacity=".55"/><stop offset=".45" stop-color="#ff8a4a" stop-opacity=".16"/>
 <stop offset="1" stop-color="#ff8a4a" stop-opacity="0"/></radialGradient>
<radialGradient id="firefly"><stop offset="0" stop-color="#fff7c2"/><stop offset=".25" stop-color="#f3e58f" stop-opacity=".9"/>
 <stop offset="1" stop-color="#f3e58f" stop-opacity="0"/></radialGradient>
<radialGradient id="planet" cx=".32" cy=".28" r=".9"><stop offset="0" stop-color="#f7dcaa"/><stop offset=".5" stop-color="#d69168"/>
 <stop offset="1" stop-color="#4f2d4b"/></radialGradient>
<linearGradient id="planetShade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1030" stop-opacity="0"/>
 <stop offset="1" stop-color="#1a1030"/></linearGradient>
<linearGradient id="tail" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".95"/>
 <stop offset=".2" stop-color="#d7e5ff" stop-opacity=".6"/><stop offset="1" stop-color="#8fb0ff" stop-opacity="0"/></linearGradient>
<linearGradient id="tailGlow" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#a9c4ff" stop-opacity=".5"/>
 <stop offset="1" stop-color="#a9c4ff" stop-opacity="0"/></linearGradient>
<linearGradient id="rim" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1200" y2="0">
 <stop offset="0" stop-color="#ffb27a" stop-opacity="0"/><stop offset=".45" stop-color="#ffb27a" stop-opacity=".55"/>
 <stop offset=".75" stop-color="#ffc79a" stop-opacity=".4"/><stop offset="1" stop-color="#ffb27a" stop-opacity="0"/></linearGradient>
<linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c46c69" stop-opacity="0"/>
 <stop offset="1" stop-color="#c46c69" stop-opacity=".38"/></linearGradient>
<linearGradient id="scrim" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#04051a" stop-opacity=".5"/>
 <stop offset=".75" stop-color="#04051a" stop-opacity="0"/></linearGradient>
<filter id="blur18" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="18"/></filter>
<filter id="blur14" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="14"/></filter>
"""

CSS = """
.br{animation:br 6s ease-in-out infinite}@keyframes br{0%,100%{opacity:.25}50%{opacity:1}}
.fl{animation:fl 5s linear infinite}@keyframes fl{0%,100%{opacity:1}46%{opacity:1}48%{opacity:.1}50%{opacity:.9}52%{opacity:.2}55%{opacity:1}}
.off{animation:off 12s ease-in-out infinite}@keyframes off{0%,30%{opacity:1}42%,66%{opacity:0}80%,100%{opacity:1}}
.cam{animation:cam 30s ease-in-out infinite alternate}
@keyframes cam{from{transform:translate(calc(var(--a) * -1),0)}to{transform:translate(var(--a),calc(var(--a) * -.12))}}
.cl{fill:none;stroke:#ffe8bb;stroke-opacity:.55;stroke-width:1;stroke-dasharray:1;animation:cl 20s ease-in-out infinite}
@keyframes cl{0%{stroke-dashoffset:1;opacity:0}4%{opacity:1}24%{stroke-dashoffset:0}86%{stroke-dashoffset:0;opacity:1}97%{opacity:0;stroke-dashoffset:0}100%{stroke-dashoffset:1;opacity:0}}
.clab{animation:clab 20s ease-in-out infinite}@keyframes clab{0%,10%{opacity:0}26%,84%{opacity:.8}97%,100%{opacity:0}}
.float{animation:float 12s ease-in-out infinite alternate}@keyframes float{from{transform:translateY(-3px)}to{transform:translateY(5px)}}
.moonglow{animation:mg 7s ease-in-out infinite}@keyframes mg{0%,100%{opacity:.35}50%{opacity:.75}}
.vesper{animation:vs 5s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes vs{0%,100%{transform:scale(.92);opacity:.8}50%{transform:scale(1.12);opacity:1}}
.mist1{animation:mist1 38s ease-in-out infinite alternate}@keyframes mist1{from{transform:translateX(-80px)}to{transform:translateX(90px)}}
.mist2{animation:mist2 52s ease-in-out infinite alternate}@keyframes mist2{from{transform:translateX(90px)}to{transform:translateX(-80px)}}
.sway{animation:sway 7s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 100%}
@keyframes sway{from{transform:skewX(-1.6deg)}to{transform:skewX(1.6deg)}}
.fireglow{animation:fg 2.6s steps(9) infinite}@keyframes fg{0%{opacity:.85}20%{opacity:1}35%{opacity:.75}55%{opacity:.95}70%{opacity:.8}100%{opacity:.9}}
.fl1,.fl2,.fl3{transform-box:fill-box;transform-origin:50% 100%}
.fl1{animation:fla .9s ease-in-out infinite alternate}.fl2{animation:fla .7s ease-in-out infinite alternate-reverse}.fl3{animation:fla .5s ease-in-out infinite alternate}
@keyframes fla{0%{transform:scale(.88,.92) skewX(-4deg)}100%{transform:scale(1.06,1.12) skewX(4deg)}}
.lantern{animation:lt 4s ease-in-out infinite}@keyframes lt{0%,100%{opacity:.7}40%{opacity:.95}60%{opacity:.8}}
.spark{animation:spark 2.4s ease-out infinite}
@keyframes spark{0%{transform:translate(0,0);opacity:0}10%{opacity:1}100%{transform:translate(var(--dx),-46px);opacity:0}}
.draw{stroke-dasharray:1;animation:draw 9s cubic-bezier(.6,.05,.3,1) 1s infinite both}
@keyframes draw{0%{stroke-dashoffset:1}28%,62%{stroke-dashoffset:0}84%,100%{stroke-dashoffset:-1}}
"""


def build():
    met, met_css = meteors()
    body = (
        f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
        f'<ellipse cx="660" cy="520" rx="760" ry="230" fill="url(#dusk)"/>'
        f'<g class="cam" style="--a:3px">{milky_way()}{stars()}{cancer()}{planet()}{vesper()}</g>'
        f'{met}{land()}{fireflies()}{title_block()}'
    )
    return svg(W, H, "Alto Vesper: designer, developer, visual storyteller",
               "An animated dusk sky over a mountain camp: twinkling stars that switch on and off, shooting stars of random size "
               "from one radiant, the constellation Cancer, a ringed planet, a crescent moon, layered mountains that move in "
               "parallax, drifting mist, swaying pines, a campfire, a tent, fireflies and a telescope. The text reads Alto Vesper, "
               "designer, developer, visual storyteller, creating is drawing, erasing, and drawing again, with game 8 years, "
               "design 5 years, code 4 years and sound 2 years.",
               body, CSS + met_css, DEFS)


if __name__ == "__main__":
    print(save("hero.svg", build()))
