#!/usr/bin/env python3
"""Generates the original 8-bit pixel art SVGs used by the profile README.

Run:  python3 scripts/build_art.py     (writes into assets/)
Everything is drawn from rectangles, so there are no fonts or external files.
"""
import base64
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
W = 840

SKY = "#5c94fc"
GOLD = "#fcbc3c"
WHITE = "#ffffff"
BLACK = "#000000"

FONT = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01110 10001 10000 10000 10000 10001 01110",
    "D": "11110 10001 10001 10001 10001 10001 11110",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01111",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "11111 00100 00100 00100 00100 00100 11111",
    "J": "00111 00010 00010 00010 00010 10010 01100",
    "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001",
    "N": "10001 11001 10101 10011 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "P": "11110 10001 10001 11110 10000 10000 10000",
    "Q": "01110 10001 10001 10001 10101 10010 01101",
    "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110",
    "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 11011 10001",
    "X": "10001 10001 01010 00100 01010 10001 10001",
    "Y": "10001 10001 01010 00100 00100 00100 00100",
    "Z": "11111 00001 00010 00100 01000 10000 11111",
    "0": "01110 10001 10011 10101 11001 10001 01110",
    "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00010 00100 01000 11111",
    "3": "11110 00001 00001 01110 00001 00001 11110",
    "4": "00010 00110 01010 10010 11111 00010 00010",
    "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "00110 01000 10000 11110 10001 10001 01110",
    "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110",
    "9": "01110 10001 10001 01111 00001 00010 01100",
    "-": "00000 00000 00000 11111 00000 00000 00000",
    "+": "00000 00100 00100 11111 00100 00100 00000",
    ".": "00000 00000 00000 00000 00000 01100 01100",
    "!": "00100 00100 00100 00100 00100 00000 00100",
    ":": "00000 00100 00000 00000 00000 00100 00000",
    "?": "01110 10001 00001 00010 00100 00000 00100",
    "/": "00001 00001 00010 00100 01000 10000 10000",
    " ": "00000 00000 00000 00000 00000 00000 00000",
}


def rects(grid, pal, x, y, s):
    out = []
    for r, row in enumerate(grid):
        c = 0
        while c < len(row):
            ch = row[c]
            if ch in pal:
                e = c
                while e < len(row) and row[e] == ch:
                    e += 1
                out.append(
                    f'<rect x="{x + c * s}" y="{y + r * s}" width="{(e - c) * s}" height="{s}" fill="{pal[ch]}"/>'
                )
                c = e
            else:
                c += 1
    return "".join(out)


def text_width(t, s):
    return len(t) * 6 * s - s


def text(t, x, y, s, fill=WHITE, shadow=BLACK):
    rows = [""] * 7
    for ch in t.upper():
        g = FONT.get(ch, FONT[" "]).split()
        for i in range(7):
            rows[i] += g[i] + "0"
    out = ""
    if shadow:
        out += rects(rows, {"1": shadow}, x + s, y + s, s)
    return out + rects(rows, {"1": fill}, x, y, s)


def centered(t, y, s, fill=WHITE, shadow=BLACK, width=W):
    return text(t, (width - text_width(t, s)) // 2, y, s, fill, shadow)


# ---------- tiles and sprites (all original designs) ----------

def qblock_grid():
    g = [["o"] * 16 for _ in range(16)]
    for i in range(16):
        g[0][i] = "w"
        g[i][0] = "w"
    for i in range(16):
        g[15][i] = "k"
        g[i][15] = "k"
    for r, c in ((2, 2), (2, 13), (13, 2), (13, 13)):
        g[r][c] = "k"
    mark = ["..dddd..", ".dd..dd.", ".dd..dd.", ".....dd.", "....dd..",
            "...dd...", "...dd...", "........", "...dd...", "...dd..."]
    for r, row in enumerate(mark):
        for c, ch in enumerate(row):
            if ch == "d":
                g[r + 3][c + 4] = "d"
    return ["".join(r) for r in g]


def brick_grid():
    g = [["b"] * 16 for _ in range(16)]
    for c in range(16):
        g[0][c] = "h"
        g[8][c] = "h"
        g[7][c] = "k"
        g[15][c] = "k"
    for r in range(0, 7):
        g[r][7] = "k"
        g[r][15] = "k"
    for r in range(8, 15):
        g[r][3] = "k"
        g[r][11] = "k"
    return ["".join(r) for r in g]


def ground_grid():
    g = [["b"] * 16 for _ in range(16)]
    for i in range(16):
        g[0][i] = "h"
        g[i][0] = "h"
    for i in range(16):
        g[15][i] = "k"
        g[i][15] = "k"
    for r, c in ((5, 10), (6, 10), (7, 9), (8, 9), (9, 8), (10, 8), (10, 4), (11, 5), (3, 4), (3, 5)):
        g[r][c] = "k"
    return ["".join(r) for r in g]


def hill_grid(width):
    rows = []
    r = 0
    while True:
        w = 4 + 2 * r
        if w > width:
            break
        row = ["g"] * w
        row[0] = row[-1] = "e"
        if r == 0:
            row = ["e"] * w
        pad = (width - w) // 2
        rows.append("." * pad + "".join(row) + "." * pad)
        r += 1
    rows = [list(x) for x in rows]
    mid = width // 2
    for dr, dc in ((8, -2), (9, -2), (10, -2), (9, -1), (12, 5), (13, 5), (14, 5), (13, 6), (18, -8), (19, -8), (19, -7)):
        if dr < len(rows):
            rows[dr][mid + dc] = "e"
    return ["".join(x) for x in rows]


def pipe_grid(width, height):
    row = ["g"] * width
    row[0] = "k"
    row[1] = row[2] = "l"
    row[4] = "l"
    row[-4] = row[-3] = row[-2] = "d"
    row[-1] = "k"
    rows = ["".join(row) for _ in range(height)]
    return rows


CLOUD = [
    ".....WWWW.........",
    "...WWWWWWWW..WWW..",
    "..WWWWWWWWWWWWWWW.",
    ".WWWWWWWWWWWWWWWWW",
    "WWWWWWWWWWWWWWWWWW",
    "WWWWWWWWWWWWWWWWWW",
    ".sWWWWWsssWWWWWss.",
    "..sssss...sssss...",
]
COIN = [
    "...yyyy...",
    "..yyyyyy..",
    ".yyywwyyy.",
    ".yywyyyoy.",
    "yyywyyyoyy",
    "yyywyyyoyy",
    "yyywyyyoyy",
    "yyywyyyoyy",
    "yyywyyyoyy",
    "yyywyyyoyy",
    ".yywyyyoy.",
    ".yyyooyyy.",
    "..yyyyyy..",
    "...yyyy...",
]
# Pixel version of Abid, based on his GitHub avatar: black quiff, red/blue
# glasses, stubble, red hoodie with white strings over a blue tee.
HERO = [
    "....KKKKKK..",
    "..KKKKKKKKK.",
    "..KKKKKKKK..",
    "..KKSSSSSS..",
    "..KKKKKKKKK.",
    "..KKrrKLLK..",
    "..SSSSSSSS..",
    "...ssssss...",
    "...RRTTRR...",
    "..RRWTTWRR..",
    ".SRRWTTWRRS.",
    ".SRRRTTRRRS.",
    "...RRRRRR...",
    "...DDDDDD...",
    "...DD..DD...",
    "..KKK..KKK..",
]
FLAG = ["WWWWWWWW", ".WWWWWWW", "..WWWWWW", "...WWWWW", "....WWWW", ".....WWW", "......WW", ".......W"]

P_Q = {"o": "#fc9838", "w": "#ffe0a0", "k": BLACK, "d": "#c84c0c"}
P_BRICK = {"b": "#c84c0c", "h": "#fcbc9c", "k": BLACK}
P_CLOUD = {"W": WHITE, "s": "#bcd8fc"}
P_BUSH = {"W": "#80d010", "s": "#00a800"}
P_COIN = {"y": GOLD, "w": "#fff0b0", "o": "#c87800"}
P_HILL = {"g": "#00a800", "e": "#005800"}
P_PIPE = {"g": "#00a800", "l": "#b8f818", "d": "#006800", "k": BLACK}
P_HERO = {"K": "#101010", "S": "#e8b078", "s": "#c08a58", "r": "#ff4040", "L": "#2060e0",
          "R": "#d02828", "T": "#5878c8", "W": WHITE, "D": "#404858"}


def defs(s=3):
    return (
        "<defs>"
        f'<g id="q">{rects(qblock_grid(), P_Q, 0, 0, s)}</g>'
        f'<g id="brick">{rects(brick_grid(), P_BRICK, 0, 0, s)}</g>'
        f'<g id="ground">{rects(ground_grid(), P_BRICK, 0, 0, s)}</g>'
        f'<g id="cloud">{rects(CLOUD, P_CLOUD, 0, 0, s)}</g>'
        f'<g id="bush">{rects(CLOUD, P_BUSH, 0, 0, s)}</g>'
        f'<g id="coin">{rects(COIN, P_COIN, -5 * s, -7 * s, s)}</g>'
        f'<g id="hero">{rects(HERO, P_HERO, 0, 0, s)}</g>'
        "</defs>"
    )


def custom_sprite(name):
    """Returns a data URI for assets/<name>.(png|webp|gif) if you have added one, else None."""
    for ext, mime in (("png", "image/png"), ("webp", "image/webp"), ("gif", "image/gif")):
        path = os.path.join(OUT, f"{name}.{ext}")
        if os.path.exists(path):
            with open(path, "rb") as f:
                return f"data:{mime};base64," + base64.b64encode(f.read()).decode()
    return None


def hero(x, y, jump_times=None):
    """Hero in a 48x48 box at (x, y). Uses assets/hero.* (and assets/hero-jump.* while
    jumping) when those files exist; otherwise the built-in pixel character."""
    stand, jump = custom_sprite("hero"), custom_sprite("hero-jump")
    if not stand:
        return f'<use href="#hero" x="{x + 6}" y="{y}"/>'
    img = ('<image href="{}" x="%d" y="%d" width="48" height="48" preserveAspectRatio="xMidYMax meet" '
           'style="image-rendering:pixelated"{}>{}</image>') % (x, y)
    if not (jump and jump_times):
        return img.format(stand, "", "")
    t0, t1 = jump_times
    anim = ('<animate attributeName="opacity" values="{a};{a};{b};{b}" keyTimes="0;%s;%s;1" '
            'calcMode="discrete" dur="3s" repeatCount="indefinite"/>') % (t0, t1)
    return (img.format(stand, ' opacity="0"', anim.format(a=0, b=1)) +
            img.format(jump, "", anim.format(a=1, b=0)))


def spinning_coin(cx, cy, delay=0.0):
    return (
        f'<g transform="translate({cx} {cy})"><g>'
        f'<animateTransform attributeName="transform" type="scale" values="1 1;0.15 1;1 1" '
        f'dur="1.2s" begin="{delay}s" repeatCount="indefinite"/>'
        '<use href="#coin"/></g></g>'
    )


def pipe(x, top, bottom, s=3):
    lip = pipe_grid(32, 8)
    lip[0] = "k" * 32
    lip[-1] = "k" * 32
    body_h = (bottom - top) // s - 8
    return rects(lip, P_PIPE, x, top, s) + rects(pipe_grid(28, body_h), P_PIPE, x + 2 * s, top + 8 * s, s)


def svg(width, height, body, label):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
        f'height="{height}" shape-rendering="crispEdges" role="img" aria-label="{label}">'
        f"<title>{label}</title>{body}</svg>\n"
    )


def ground_row(y, s=3):
    t = 16 * s
    return "".join(f'<use href="#ground" x="{x}" y="{y}"/>' for x in range(0, W, t))


# ---------- compositions ----------

def header():
    H, G = 360, 264  # canvas height, ground line
    b = defs() + f'<rect width="{W}" height="{H}" fill="{SKY}"/>'
    # HUD
    for x, label, value in ((24, "PLAYER", "ABID HASAN"), (230, "WORLD", "DHAKA-BD"),
                            (440, "CLASS", "PRODUCT+CODE"), (740, "SINCE", "2016")):
        b += text(label, x, 10, 2, GOLD) + text(value, x, 28, 2)
    # scenery
    b += '<use href="#cloud" x="24" y="64"/><use href="#cloud" x="650" y="70"/>'
    hill = hill_grid(60)
    b += rects(hill, P_HILL, 270, G - len(hill) * 3, 3)
    b += '<use href="#bush" x="548" y="240"/>'
    b += pipe(660, 168, G)
    # title
    b += centered("ABID HASAN", 54, 6)
    b += centered("PRODUCT PERSON WHO SHIPS CODE", 108, 2)
    b += ('<g>' + centered("- PRESS START -", 138, 2, GOLD) +
          '<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1s" repeatCount="indefinite"/></g>')
    # coin popping out of the block
    b += ('<g opacity="0"><use href="#coin" x="144" y="110"/>'
          '<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.12;0.13;0.3;0.4;1" dur="3s" repeatCount="indefinite"/>'
          '<animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 -42;0 -42" keyTimes="0;0.12;0.35;1" dur="3s" repeatCount="indefinite"/></g>')
    # blocks
    b += '<use href="#brick" x="72" y="132"/><use href="#brick" x="168" y="132"/>'
    b += ('<g><use href="#q" x="120" y="132"/>'
          '<animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 -9;0 0;0 0" keyTimes="0;0.11;0.15;0.2;1" dur="3s" repeatCount="indefinite"/></g>')
    # floating coins
    for i, cx in enumerate((480, 520, 560)):
        b += spinning_coin(cx, 196, i * 0.15)
    # hero jumping into the block
    b += ('<g>' + hero(120, 216, (0.01, 0.24)) + ''
          '<animateTransform attributeName="transform" type="translate" values="0 0;0 -36;0 0;0 0" keyTimes="0;0.12;0.24;1" '
          'calcMode="spline" keySplines="0 0.6 0.4 1;0.6 0 1 0.4;0 0 1 1" dur="3s" repeatCount="indefinite"/></g>')
    b += ground_row(G) + ground_row(G + 48)
    return svg(W, H, b, "Abid Hasan - product person who ships code. 8-bit platformer banner.")


def section(world, title):
    H = 72
    b = defs() + f'<rect width="{W}" height="{H}" fill="{BLACK}"/>'
    b += '<use href="#q" x="12" y="12"/>'
    b += text(world, 76, 12, 2, GOLD, None)
    b += text(title, 76, 36, 3, WHITE, None)
    for i, cx in enumerate((716, 756, 796)):
        b += spinning_coin(cx, 36, i * 0.15)
    return svg(W, H, b, f"{world}: {title}")


def footer():
    H, G = 180, 132
    b = defs() + f'<rect width="{W}" height="{H}" fill="{SKY}"/>'
    b += '<use href="#cloud" x="470" y="18"/><use href="#cloud" x="760" y="52"/>'
    b += text("THANKS FOR VISITING!", 36, 28, 3)
    b += text("SEE YOU IN THE NEXT LEVEL", 36, 64, 2, GOLD)
    b += '<use href="#bush" x="250" y="108"/>'
    # flagpole
    px = 660
    b += f'<rect x="{px}" y="30" width="6" height="{G - 30 - 48}" fill="#80d010"/>'
    b += f'<rect x="{px - 3}" y="18" width="12" height="12" fill="#00a800"/>'
    b += rects(FLAG, {"W": "#00cc76"}, px - 24, 33, 3)
    b += f'<use href="#brick" x="{px - 21}" y="{G - 48}"/>'
    b += hero(554, G - 48)
    b += ground_row(G)
    return svg(W, H, b, "Thanks for visiting! See you in the next level.")


def main():
    os.makedirs(OUT, exist_ok=True)
    files = {
        "header.svg": header(),
        "world-1-1.svg": section("WORLD 1-1", "PLAYER SELECT"),
        "world-1-2.svg": section("WORLD 1-2", "POWER-UPS"),
        "world-1-3.svg": section("WORLD 1-3", "LEVELS CLEARED"),
        "world-1-4.svg": section("WORLD 1-4", "SCORE BOARD"),
        "world-1-5.svg": section("WORLD 1-5", "WARP ZONE"),
        "footer.svg": footer(),
    }
    for name, data in files.items():
        with open(os.path.join(OUT, name), "w") as f:
            f.write(data)
        print(f"{name}: {len(data) / 1024:.1f} KB")


if __name__ == "__main__":
    main()
