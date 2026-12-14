# Code arm, vitamins round: writes attempt1-3.svg from the same brief.
# Each attempt is a different take; capsules are scattered with a fixed seed.
import random, math, os

W, H = 1536, 896
OUT = os.path.dirname(os.path.abspath(__file__))
COLORS = [("#e94f37", "#f6c344"), ("#3f88c5", "#f2f2f2"), ("#44bba4", "#f2f2f2"),
          ("#f18f01", "#c73e1d"), ("#8e5ca8", "#f6e7ff"), ("#f6c344", "#e2a400")]

def capsule(x, y, ang, s, c, shade=True):
    a, b = c
    w, h = 34 * s, 14 * s
    g = f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.0f})">'
    g += f'<rect x="{-w/2:.1f}" y="{-h/2:.1f}" width="{w/2:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="{a}"/>'
    g += f'<rect x="0" y="{-h/2:.1f}" width="{w/2:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="{b}"/>'
    g += f'<rect x="{-w/2+3:.1f}" y="{-h/2+2:.1f}" width="{w-6:.1f}" height="{h/4:.1f}" rx="2" fill="#fff" opacity="0.45"/>'
    if shade:
        g += f'<rect x="{-w/2:.1f}" y="{-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="none" stroke="#000" stroke-opacity="0.18"/>'
    return g + "</g>"

def fill_jar(rng, poly_test, box, n, s):
    x0, y0, x1, y1 = box
    out = []
    for _ in range(n * 4):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        if poly_test(x, y):
            out.append(capsule(x, y, rng.uniform(0, 180), s, rng.choice(COLORS)))
        if len(out) >= n:
            break
    return "".join(out)

def receipt(x, y, lines, curl=True):
    g = f'<g transform="translate({x},{y}) rotate(-6)">'
    g += '<path d="M0 0 H260 V330 q-130 40 -260 0 Z" fill="#fbfaf5" stroke="#d8d3c4"/>'
    if curl:
        g += '<path d="M0 330 q130 40 260 0 q-20 40 -60 52 q-80 10 -200 -52 Z" fill="#e9e5d8"/>'
    g += '<g font-family="Menlo, monospace" font-size="16" fill="#5a5a5a">'
    for i, (t, p) in enumerate(lines):
        g += f'<text x="18" y="{40 + i*30}">{t}</text><text x="242" y="{40 + i*30}" text-anchor="end">{p}</text>'
    return g + "</g></g>"

LINES = [("NB MAG GLYC", "16.39"), ("NB PROBTC 70", "24.99"), ("NB ULTRA DLX", "59.97"),
         ("KS PAPER TWL", "22.99"), ("", ""), ("TOTAL", "124.34")]

def wood(y0):
    s = f'<rect y="{y0}" width="{W}" height="{H-y0}" fill="#a8743f"/>'
    rng = random.Random(4)
    for i in range(14):
        yy = y0 + 12 + i * 22
        s += f'<path d="M0 {yy} Q{W/2} {yy + rng.uniform(-8, 8)} {W} {yy}" stroke="#8d5f30" stroke-width="2" fill="none" opacity="0.5"/>'
    return s

def blender(cx, base_y, scale=1.0):
    # jar as trapezoid, wider at top
    top_w, bot_w, jh = 300 * scale, 220 * scale, 420 * scale
    ty = base_y - 150 * scale - jh
    pts = [(cx - top_w/2, ty), (cx + top_w/2, ty), (cx + bot_w/2, ty + jh), (cx - bot_w/2, ty + jh)]
    def inside(x, y):
        if not (ty + 40 * scale < y < ty + jh - 10): return False
        f = (y - ty) / jh
        half = (top_w + (bot_w - top_w) * f) / 2 - 14
        return abs(x - cx) < half
    poly = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    base = (f'<path d="M{cx-150*scale:.0f} {base_y} L{cx-125*scale:.0f} {base_y-150*scale:.0f} '
            f'H{cx+125*scale:.0f} L{cx+150*scale:.0f} {base_y} Z" fill="#2b2b2e"/>'
            f'<circle cx="{cx:.0f}" cy="{base_y-70*scale:.0f}" r="{22*scale:.0f}" fill="#4a4a50" stroke="#9a9aa2" stroke-width="3"/>')
    lid = f'<rect x="{cx-top_w/2-8:.0f}" y="{ty-34*scale:.0f}" width="{top_w+16:.0f}" height="{36*scale:.0f}" rx="8" fill="#2b2b2e"/>'
    handle = f'<path d="M{cx+top_w/2-6:.0f} {ty+60*scale:.0f} h{60*scale:.0f} v{220*scale:.0f} h-{78*scale:.0f}" fill="none" stroke="#2b2b2e" stroke-width="{22*scale:.0f}" stroke-linejoin="round"/>'
    glass_back = f'<polygon points="{poly}" fill="#dfeef3" opacity="0.55"/>'
    glass_front = (f'<polygon points="{poly}" fill="none" stroke="#9fb7c0" stroke-width="5"/>'
                   f'<path d="M{cx-top_w/2+26:.0f} {ty+30:.0f} L{cx-bot_w/2+24:.0f} {ty+jh-30:.0f}" stroke="#fff" stroke-width="10" opacity="0.5"/>')
    return handle + base + glass_back, inside, (cx - top_w/2, ty, cx + top_w/2, ty + jh), glass_front + lid

def attempt(n, bg, table_y, jar_x, receipt_xy, spill_n, scale, title=None):
    rng = random.Random(n)
    back, inside, box, front = blender(jar_x, table_y + 40, scale)
    caps = fill_jar(rng, inside, box, 170, 1.15 * scale)
    spill = "".join(capsule(rng.uniform(jar_x + 160, jar_x + 520), rng.uniform(table_y + 90, table_y + 250),
                            rng.uniform(0, 180), 1.3, rng.choice(COLORS)) for _ in range(spill_n))
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', bg,
           wood(table_y), f'<ellipse cx="{jar_x}" cy="{table_y+44}" rx="190" ry="22" fill="#000" opacity="0.18"/>',
           back, caps, front, spill, receipt(*receipt_xy, LINES)]
    if title:
        svg.append(title)
    svg.append("</svg>")
    open(os.path.join(OUT, f"attempt{n}.svg"), "w").write("".join(svg))

# 1: kitchen wall, jar left, receipt right
attempt(1, '<rect width="1536" height="896" fill="#efe7da"/><rect y="0" width="1536" height="520" fill="#f3ede3"/>',
        560, 470, (1000, 470), 14, 1.0)
# 2: tiled backsplash, centered jar, receipt lower right
tiles = '<rect width="1536" height="896" fill="#e8eef0"/>' + "".join(
    f'<rect x="{x}" y="{y}" width="94" height="44" fill="none" stroke="#cfd9dd" stroke-width="3"/>'
    for y in range(0, 560, 48) for x in range((y // 48 % 2) * -48, 1536, 96))
attempt(2, tiles, 540, 640, (1080, 520), 18, 1.0)
# 3: dark moody counter, bigger jar
attempt(3, '<rect width="1536" height="896" fill="#2c2a33"/><circle cx="520" cy="200" r="420" fill="#ffffff" opacity="0.05"/>',
        600, 520, (1040, 520), 12, 1.1)
print("ok")
