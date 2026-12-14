# Code arm, Splendor round: top-down game-night table, 3 variants.
import random, math, os

W, H = 1536, 896
OUT = os.path.dirname(os.path.abspath(__file__))
GEMS = {"ruby": "#d1344a", "sapphire": "#2f6fd1", "emerald": "#1f9d6b", "onyx": "#3a3a40", "diamond": "#e9eef2"}
GOLD = "#e0b23a"
SKIN = ["#f1c9a5", "#c98e64", "#8d5a3b", "#e8b48f", "#a86b46", "#f3d3b6"]

def gem(x, y, r, c):
    pts = [(x, y - r), (x + r, y - r * .2), (x + r * .6, y + r), (x - r * .6, y + r), (x - r, y - r * .2)]
    p = " ".join(f"{a:.0f},{b:.0f}" for a, b in pts)
    return (f'<polygon points="{p}" fill="{c}" stroke="#000" stroke-opacity=".35" stroke-width="2"/>'
            f'<polygon points="{x:.0f},{y-r:.0f} {x+r*.45:.0f},{y-r*.1:.0f} {x-r*.45:.0f},{y-r*.1:.0f}" fill="#fff" opacity=".35"/>')

def chip_stack(x, y, c, n):
    s = ""
    for i in range(n):
        yy = y - i * 7
        s += (f'<ellipse cx="{x}" cy="{yy+4}" rx="38" ry="15" fill="#000" opacity=".25"/>'
              f'<ellipse cx="{x}" cy="{yy}" rx="38" ry="15" fill="{c}" stroke="#fff" stroke-width="3" stroke-dasharray="8 6"/>')
    top = y - (n - 1) * 7
    return s + gem(x, top - 6, 14, c if c != "#e9eef2" else "#cfe3f0")

def card(x, y, rng, ang):
    name, c = rng.choice(list(GEMS.items()))
    pts = rng.choice(["", "", "1", "2", "3"])
    s = f'<g transform="translate({x},{y}) rotate({ang:.1f})">'
    s += '<rect x="-48" y="-68" width="96" height="136" rx="8" fill="#000" opacity=".25" transform="translate(4,5)"/>'
    s += f'<rect x="-48" y="-68" width="96" height="136" rx="8" fill="#f7f1e3" stroke="#c9b98f" stroke-width="2"/>'
    # illustration: little landscape band
    hue = rng.choice(["#9ec5a7", "#c9a27a", "#a7b8d6", "#d6b48a"])
    s += f'<rect x="-42" y="-30" width="84" height="70" rx="4" fill="{hue}"/>'
    s += f'<path d="M-42 20 L-18 -6 L4 14 L22 -10 L42 12 V40 H-42 Z" fill="#000" opacity=".18"/>'
    s += f'<circle cx="24" cy="-16" r="8" fill="#fff" opacity=".6"/>'
    s += gem(30, -52, 11, c)
    if pts:
        s += f'<text x="-38" y="-42" font-family="Georgia, serif" font-size="24" font-weight="bold" fill="#3a2a10">{pts}</text>'
    for i in range(rng.randint(1, 3)):
        cc = rng.choice(list(GEMS.values()))
        s += f'<circle cx="{-32 + i*20}" cy="54" r="8" fill="{cc}" stroke="#000" stroke-opacity=".3"/>'
    return s + "</g>"

def hand(x, y, ang, skin, sleeve):
    s = f'<g transform="translate({x},{y}) rotate({ang:.0f})">'
    s += f'<rect x="-46" y="40" width="92" height="400" rx="40" fill="{sleeve}"/>'
    s += f'<rect x="-34" y="10" width="68" height="60" rx="26" fill="{skin}"/>'
    s += f'<ellipse cx="0" cy="-4" rx="44" ry="50" fill="{skin}"/>'
    for i, (fx, fl) in enumerate([(-30, 46), (-10, 58), (10, 60), (30, 50)]):
        s += f'<rect x="{fx-9}" y="{-4-fl}" width="18" height="{fl}" rx="9" fill="{skin}"/>'
    s += f'<rect x="38" y="-10" width="16" height="44" rx="8" fill="{skin}" transform="rotate(-30 46 12)"/>'
    s += f'<ellipse cx="0" cy="-4" rx="44" ry="50" fill="#000" opacity=".06"/>'
    return s + "</g>"

def table(variant):
    base = {1: "#9a6a3a", 2: "#7b4d2a", 3: "#b07c4a"}[variant]
    rng = random.Random(variant * 7)
    s = f'<rect width="{W}" height="{H}" fill="{base}"/>'
    for i in range(0, W, 128):
        s += f'<rect x="{i}" width="2" height="{H}" fill="#000" opacity=".15"/>'
        for _ in range(4):
            yy = rng.uniform(0, H)
            s += f'<path d="M{i+10} {yy} q50 {rng.uniform(-30, 30):.0f} 108 0" stroke="#000" opacity=".08" fill="none" stroke-width="2"/>'
    s += f'<radialGradient id="v{variant}"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>'
    return s

def attempt(n):
    rng = random.Random(n)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', table(n)]
    # three rows of four cards, centered
    for row in range(3):
        for col in range(4):
            out.append(card(520 + col * 112, 220 + row * 160, rng, rng.uniform(-3, 3)))
    # chip stacks along the right of the card market
    cols = list(GEMS.values()) + [GOLD]
    for i, c in enumerate(cols):
        out.append(chip_stack(1040 + (i % 3) * 90, 330 + (i // 3) * 150, c, rng.randint(4, 7)))
    # hands reaching in from edges
    spots = [(330, 760, 25), (1230, 760, -25), (150, 420, 70), (1390, 420, -70), (420, 120, 160), (1150, 120, -160)]
    rng.shuffle(spots)
    for i, (x, y, a) in enumerate(spots[:3 + n]):
        out.append(hand(x + rng.uniform(-40, 40), y, a + rng.uniform(-10, 10), rng.choice(SKIN),
                        rng.choice(["#334155", "#7f1d1d", "#14532d", "#1e3a8a", "#57534e", "#6b21a8"])))
    out.append(f'<rect width="{W}" height="{H}" fill="url(#v{n})"/>')
    out.append("</svg>")
    open(os.path.join(OUT, f"attempt{n}.svg"), "w").write("".join(out))

for n in (1, 2, 3):
    attempt(n)
print("ok")
