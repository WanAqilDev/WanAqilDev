#!/usr/bin/env python3
"""Draws the profile banner: one pixel-art SVG per theme, animated with CSS only (GitHub shows SVGs as images: no JS).

    python3 tools/build_scene.py            -> assets/scene-night.svg, assets/scene-day.svg
    python3 tools/build_scene.py --at 5.5   -> /tmp-style frozen frames for checking, written next to --out

Everything runs on one clock of LOOP seconds, so the story stays in step. Times below are seconds on that clock.
"""
import argparse
import os

W, H, G = 360, 124, 98  # canvas, and the y of the ground line
LOOP = 16.0

# The walking surface. FLOOR is the workshop floor; each stair is (first x, top y, width). Feet stand one pixel above.
FLOOR = 88
STAIRS = [(67, 90, 4), (70, 92, 4), (73, 94, 4), (76, 96, 4)]
AGENT_W = 8
GATE_LEFT = 134                                            # left post of the review gate
DOORS = {"a1": (193, 199), "a2": (230, 255), "a3": (295, 299)}  # observatory door, warung stage, server-shed door


def surface(left):
    """Top of whatever is under an agent whose left edge is at `left` (its centre decides)."""
    centre = left + AGENT_W / 2
    if centre < STAIRS[0][0]:
        return FLOOR
    for (x, y, w), nxt in zip(STAIRS, STAIRS[1:] + [(STAIRS[-1][0] + 4, G, 0)]):
        if centre < nxt[0]:
            return y
    return G

NIGHT = {
    "sky0": "#1a1c47", "sky1": "#24265a", "sky2": "#35316d", "sky3": "#4d3f7d",
    "star": "#cfc9f2", "moon": "#f7e8c3", "moonshade": "#e0cb9c",
    "hill0": "#3d3a73", "hill1": "#2b2c5e", "hill1hi": "#3a3a72",
    "grass": "#2f6b5e", "grasshi": "#3f8672", "soil": "#3a2f4f", "soil2": "#31284a", "path": "#b79b7a", "path2": "#9c8268",
    "palm": "#2c7a66", "palmhi": "#48a085", "trunk": "#6b4f55",
    "wood": "#8a5a4a", "woodhi": "#a8705a", "wooddk": "#5c3d42", "thatch": "#b5834f", "thatchdk": "#8c6142",
    "room": "#4b3150", "stone": "#a79fc0", "stonedk": "#7d7599", "metal": "#6f7aa8", "metaldk": "#4d5685",
    "off": "#2a2850", "lit": "#ffcb6b", "lithi": "#fff0c2", "awning": "#d9596b", "awning2": "#f3e6d0",
    "scaf": "#c79a5b", "text": "#f7e8c3", "sub": "#cfc9f2", "label": "#f7e8c3", "step": "#ffcb6b",
    "hair": "#1d1826", "skin": "#e0a983", "hoodie": "#34374d", "hoodiedk": "#22243a", "frame": "#0f0d16", "lens": "#cfe9f2", "trouser": "#2d3157", "ink": "#1d1826",
    "a1": "#5cc2c7", "a2": "#f08a7a", "a3": "#b99af0", "adk": "#2d2a52", "eye": "#fff0c2",
    "crate": "#c98f55", "cratedk": "#8f6140", "ok": "#6fd08c", "no": "#f0616d", "paper": "#f7e8c3", "led": "#6fd08c",
    "uniform": "#e9e4fb", "uniformdk": "#8f89c4", "glass": "#bfe3ee", "note": "#fff0c2",
}
DAY = dict(NIGHT, **{
    "sky0": "#8fd0ea", "sky1": "#a9dcee", "sky2": "#c6e8ee", "sky3": "#e3f1e6",
    "star": "#a9dcee", "moon": "#fff6d8", "moonshade": "#f5dfa3",
    "hill0": "#93b7b9", "hill1": "#6c9a93", "hill1hi": "#84b0a4",
    "grass": "#5fa65a", "grasshi": "#7cc06c", "soil": "#8b6247", "soil2": "#7a543e", "path": "#e6cda1", "path2": "#d3b585",
    "palm": "#3d9460", "palmhi": "#63b878", "trunk": "#8c6750",
    "room": "#6d4a4e", "stone": "#e4dccb", "stonedk": "#b9ae9b", "metal": "#8fa3b8", "metaldk": "#6b7f97",
    "off": "#56627a", "text": "#1f2a52", "sub": "#33406e", "label": "#fff6d8", "step": "#ffe08a", "note": "#33406e",
})

# ---------------------------------------------------------------- pixel type: rows 0-6 above the baseline, 7-8 below
FONT = {
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "A": [".##.", "#..#", "#..#", "####", "#..#", "#..#", "#..#"],
    "I": ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
    "B": ["###.", "#..#", "#..#", "###.", "#..#", "#..#", "###."],
    "K": ["#..#", "#..#", "#.#.", "##..", "#.#.", "#..#", "#..#"],
    "H": ["#..#", "#..#", "#..#", "####", "#..#", "#..#", "#..#"],
    "L": ["#...", "#...", "#...", "#...", "#...", "#...", "####"],
    "C": [".###", "#...", "#...", "#...", "#...", "#...", ".###"],
    "a": ["", "", ".##.", "...#", ".###", "#..#", ".###"],
    "b": ["#...", "#...", "###.", "#..#", "#..#", "#..#", "###."],
    "c": ["", "", ".###", "#...", "#...", "#...", ".###"],
    "d": ["...#", "...#", ".###", "#..#", "#..#", "#..#", ".###"],
    "e": ["", "", ".##.", "#..#", "####", "#...", ".###"],
    "f": [".##", "#..", "###", "#..", "#..", "#..", "#.."],
    "g": ["", "", ".###", "#..#", "#..#", "#..#", ".###", "...#", ".##."],
    "h": ["#...", "#...", "###.", "#..#", "#..#", "#..#", "#..#"],
    "i": ["#", ".", "#", "#", "#", "#", "#"],
    "k": ["#...", "#...", "#..#", "#.#.", "##..", "#.#.", "#..#"],
    "l": ["#.", "#.", "#.", "#.", "#.", "#.", ".#"],
    "m": ["", "", "####.", "#.#.#", "#.#.#", "#.#.#", "#.#.#"],
    "n": ["", "", "###.", "#..#", "#..#", "#..#", "#..#"],
    "o": ["", "", ".##.", "#..#", "#..#", "#..#", ".##."],
    "p": ["", "", "###.", "#..#", "#..#", "#..#", "###.", "#...", "#..."],
    "q": ["", "", ".###", "#..#", "#..#", "#..#", ".###", "...#", "...#"],
    "r": ["", "", "#.#", "##.", "#..", "#..", "#.."],
    "s": ["", "", ".###", "#...", ".##.", "...#", "###."],
    "t": [".#.", ".#.", "###", ".#.", ".#.", ".#.", "..#"],
    "u": ["", "", "#..#", "#..#", "#..#", "#..#", ".###"],
    "v": ["", "", "#...#", "#...#", ".#.#.", ".#.#.", "..#.."],
    "w": ["", "", "#...#", "#...#", "#.#.#", "#.#.#", ".#.#."],
    "-": ["", "", "", "", "###", "", ""],
    " ": ["..", "", "", "", "", "", ""],
}


class Layer:
    """A grid of colour names. Exports as one path per colour, with horizontal runs merged."""

    def __init__(self):
        self.px = {}

    def dot(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            self.px[(x, y)] = c

    def rect(self, x, y, w, h, c):
        for j in range(h):
            for i in range(w):
                self.dot(x + i, y + j, c)

    def art(self, x, y, rows, key):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in key:
                    self.dot(x + i, y + j, key[ch])

    def text(self, x, y, s, c, scale=1):
        for ch in s:
            rows = FONT[ch]
            for j, row in enumerate(rows):
                for i, bit in enumerate(row):
                    if bit == "#":
                        self.rect(x + i * scale, y + j * scale, scale, scale, c)
            x += (max(len(r) for r in rows) + 1) * scale
        return x

    def svg(self, pal):
        by = {}
        for (x, y), c in self.px.items():
            by.setdefault(c, set()).add((x, y))
        out = []
        for c, pts in by.items():
            d = []
            for y in sorted({p[1] for p in pts}):
                xs = sorted(p[0] for p in pts if p[1] == y)
                start = prev = xs[0]
                for x in xs[1:] + [None]:
                    if x is not None and x == prev + 1:
                        prev = x
                        continue
                    n = prev - start + 1
                    d.append(f"M{start} {y}.5h{n}")
                    start = prev = x
            out.append(f'<path stroke="{pal[c]}" d="{"".join(d)}"/>')
        return "".join(out)


def text_width(s):
    return sum(max(len(r) for r in FONT[ch]) + 1 for ch in s) - 1


# ---------------------------------------------------------------- the still world
def sky(pal):
    """Four bands with a checkerboard edge between them."""
    bands = ["sky0", "sky1", "sky2", "sky3"]
    step = G / 3.6
    out = []
    for i, c in enumerate(bands):
        a, b = round(i * step), min(G, round((i + 1) * step))
        out.append(f'<rect x="0" y="{a}" width="{W}" height="{b - a}" fill="{pal[c]}"/>')
        if i < 3:
            e = round((i + 0.72) * step)
            out.append(f'<pattern id="d{i}" width="2" height="2" patternUnits="userSpaceOnUse"><path fill="{pal[bands[i + 1]]}" d="M0 0h1v1h-1zM1 1h1v1h-1z"/></pattern>'
                       f'<rect x="0" y="{e}" width="{W}" height="{b - e}" fill="url(#d{i})"/>')
    return "".join(out)


def world():
    l = Layer()
    for x, y in [(150, 9), (171, 21), (193, 7), (214, 16), (236, 6), (258, 25), (281, 11), (346, 8), (166, 37), (205, 33), (348, 40), (228, 38)]:
        l.dot(x, y, "star")
    for y in range(-9, 10):  # moon
        for x in range(-9, 10):
            if x * x + y * y <= 81:
                l.dot(318 + x, 22 + y, "moonshade" if (x + 3) ** 2 + (y + 2) ** 2 > 74 or (x, y) in ((2, -3), (3, -3), (2, -2), (-3, 3), (-4, 3)) else "moon")

    def karst(peaks, c, hi=None):  # Ipoh limestone: near-vertical sides, round tops
        for x in range(W):
            top = 0
            for cx, half, height in peaks:
                u = (x - cx) / half
                if abs(u) < 1:
                    top = max(top, int(height * (1 - abs(u) ** 3.2) + ((x * 37 + int(cx) * 11) % 17) // 8))
            for y in range(G - top, G):
                l.dot(x, y, c)
            if hi and top:
                l.dot(x, G - top, hi)
                if (x * 29) % 13 < 3 and top > 12:  # weathered streaks down the rock
                    for k in range(3 + (x * 7) % 4, 3 + (x * 7) % 4 + 5):
                        l.dot(x, G - top + k, hi)

    karst([(96, 26, 44), (128, 18, 34), (166, 24, 52), (222, 30, 40), (262, 20, 50), (305, 34, 42), (350, 18, 34)], "hill0")
    karst([(80, 20, 22), (116, 22, 26), (150, 16, 18), (212, 20, 22), (268, 22, 24), (316, 24, 20)], "hill1", "hill1hi")

    for x in range(W):  # ground: grass lip, path, soil
        l.dot(x, G, "grasshi" if x % 7 in (0, 3) else "grass")
        l.dot(x, G + 1, "path2" if x % 11 == 4 else "path")
        l.dot(x, G + 2, "path" if x % 9 else "path2")
        for y in range(G + 3, H):
            l.dot(x, y, "soil2" if (x * 7 + y * 13) % 23 < 2 else "soil")

    def palm(x, h, lean=1):
        for k in range(h):
            l.dot(x + lean * (k * k) // (h * 4), G - 1 - k, "trunk")
            l.dot(x + 1 + lean * (k * k) // (h * 4), G - 1 - k, "trunk")
        tx, ty = x + lean * h // 4, G - h - 1
        for dx, dy in [(-7, 3), (-6, 2), (-5, 1), (-4, 0), (-3, -1), (-2, -1), (-1, 0), (0, 0), (1, 0), (2, -1), (3, -1), (4, 0), (5, 1), (6, 2), (7, 3),
                       (-5, -2), (-4, -2), (-3, -2), (5, -2), (4, -2), (3, -2), (-4, 2), (-4, 3), (-3, 1), (4, 2), (4, 3), (3, 1), (0, -1), (0, -2), (1, -3)]:
            l.dot(tx + dx, ty + dy, "palmhi" if dy < 0 else "palm")

    palm(88, 24)
    palm(112, 17, -1)
    palm(168, 21)
    palm(352, 26, -1)

    # --- the workshop: a kampung house on stilts, front wall open
    for x in (12, 13, 34, 35, 60, 61):
        for y in range(90, G):
            l.dot(x, y, "wooddk")
    l.rect(8, 68, 57, 20, "room")
    for x in range(8, 65, 6):
        for y in range(68, 88):
            if y % 4 != 1:
                l.dot(x, y, "wooddk")
    l.rect(6, 88, 61, 2, "woodhi")
    l.rect(8, 68, 2, 20, "wood")
    l.rect(63, 68, 2, 20, "wood")
    for k in range(20):  # thatch
        a, b = 36 - int(k * 1.75), 37 + int(k * 1.75)
        for x in range(a, b):
            l.dot(x, 49 + k, "thatchdk" if (k % 4 == 3) or (x + k) % 9 == 0 else "thatch")
    l.rect(34, 47, 5, 2, "wooddk")
    for x, y, w in STAIRS:  # steps down to the path
        l.rect(x, y, w, 1, "woodhi")
        l.rect(x, y + 1, w, 1, "wooddk")
    # desk and laptop
    l.rect(30, 81, 18, 1, "woodhi")
    l.rect(32, 82, 1, 6, "wood")
    l.rect(45, 82, 1, 6, "wood")
    l.rect(38, 80, 7, 1, "metaldk")
    for k in range(5):
        l.dot(43 + (4 - k) // 3, 75 + k, "metaldk")
    l.dot(50, 69, "wooddk")  # lantern hook
    l.rect(49, 70, 3, 4, "lit")
    l.dot(50, 71, "lithi")

    # --- the review gate
    for x in (134, 152):
        l.rect(x, 74, 3, G - 74, "wood")
        l.rect(x, 74, 1, G - 74, "woodhi")
    l.rect(129, 71, 31, 3, "thatchdk")
    for k in range(5):
        l.rect(133 + k, 70 - k, 23 - 2 * k, 1, "thatch")
    l.rect(131, 76, 27, 1, "wooddk")

    # --- BulanKu: a moon observatory
    l.rect(184, 76, 25, 22, "stone")
    l.rect(184, 76, 2, 22, "stonedk")
    l.rect(182, 74, 29, 2, "stonedk")
    for y in range(-12, 1):
        for x in range(-12, 13):
            if x * x + y * y <= 148:
                l.dot(196 + x, 74 + y, "stonedk" if x < -7 else "stone")
    for k in range(9):  # dome slit
        l.rect(198 + k // 3, 63 + k, 3, 1, "off")
    for k in range(5):  # telescope
        l.rect(201 + k, 64 - k, 2, 2, "metaldk")
    l.rect(188, 81, 4, 4, "off")
    l.rect(201, 81, 4, 4, "off")
    l.rect(193, 88, 7, 10, "off")

    # --- IramaBot: a warung with a small stage
    l.rect(228, 78, 30, 20, "wood")
    l.rect(230, 82, 26, 10, "off")
    for x in range(225, 261):
        for y in range(73, 79):
            if not (y == 78 and (x // 4) % 2):
                l.dot(x, y, "awning" if (x // 4) % 2 else "awning2")
    l.rect(226, 71, 34, 2, "wooddk")
    l.rect(228, 92, 30, 1, "woodhi")
    for x in (223, 259):  # speakers
        l.rect(x, 84, 5, 14, "ink")
        l.rect(x + 1, 86, 3, 3, "metaldk")
        l.rect(x + 1, 92, 3, 3, "metaldk")

    # --- Homelab: a server shed
    l.rect(275, 70, 27, 28, "metal")
    l.rect(275, 70, 2, 28, "metaldk")
    l.rect(273, 67, 31, 3, "metaldk")
    l.rect(279, 74, 14, 22, "off")
    for k in range(5):
        l.rect(280, 75 + k * 4, 12, 3, "metaldk")
    l.rect(295, 84, 5, 14, "off")

    # --- Last Call: a ticket booth, still being built
    l.rect(325, 80, 19, 18, "awning")
    l.rect(325, 80, 19, 2, "awning2")
    l.rect(329, 84, 11, 7, "off")
    l.rect(327, 91, 15, 1, "awning2")
    for x in range(323, 346):  # roof frame only: no roof yet
        if (x - 323) % 3 == 0:
            l.dot(x, 76, "scaf")
    for x in (320, 347):
        l.rect(x, 64, 1, G - 64, "scaf")
    for y in (66, 77, 88):
        l.rect(318, y, 32, 1, "scaf")
    for k in range(11):
        l.dot(321 + k * 2, 77 + k, "scaf")
        l.dot(322 + k * 2, 77 + k, "scaf")

    # --- words
    l.text(10, 9, "Wan Aqil", "text", 2)
    l.text(10, 30, "AI-native full-stack engineer", "sub")
    # The ground names the steps, not the projects: the buildings are "what gets shipped", the card lists the work.
    for word, cx, c in [("spec", 36, "step"), ("build", 94, "step"), ("review", 144, "step"), ("ship", 262, "step")]:
        l.text(cx - text_width(word) // 2, 107, word, c)
    return l


# ---------------------------------------------------------------- things that light up or move
def lit_observatory():
    l = Layer()
    for x, y, w, h in [(188, 81, 4, 4), (201, 81, 4, 4), (193, 88, 7, 10)]:
        l.rect(x, y, w, h, "lit")
        l.rect(x + 1, y + 1, w - 2, 1, "lithi")
    for k in range(9):
        l.rect(198 + k // 3, 63 + k, 3, 1, "lithi" if k < 5 else "lit")
    return l


def lit_warung():
    l = Layer()
    l.rect(230, 82, 26, 10, "lit")
    l.rect(230, 82, 26, 1, "lithi")
    l.art(238, 83, ["..AAAA..", ".AEAAEA.", ".AAAAAA.", "..adda..", ".A.aa.A.", "..a..a.."], {"A": "a2", "E": "eye", "a": "a2", "d": "adk"})
    l.rect(248, 83, 1, 9, "ink")
    l.rect(247, 83, 3, 2, "ink")
    return l


def note():
    l = Layer()
    l.art(0, 0, ["..#.", "..##", "..#.", "###.", "###."], {"#": "note"})
    return l


def leds(phase):
    l = Layer()
    for k in range(5):
        for i in range(5):
            if (i * 3 + k * 2 + phase) % 3:
                l.dot(281 + i * 2, 76 + k * 4, "led" if (i + k) % 4 else "lit")
    if phase == 0:
        l.rect(295, 84, 5, 14, "lit")
        l.rect(296, 85, 3, 1, "lithi")
    return l


SNOW = [  # matches the GitHub avatar: messy dark hair, round glasses, dark hoodie
    "..HH.HH...",
    ".HHHHHHH..",
    ".HHSSSSS..",
    ".HHGLGLG..",
    ".HHSSSSS..",
    "..dSSSS...",
    ".dOOOO....",
    "dOOOOOO%s",
    "dOOOOO....",
    ".TTTTTT...",
    ".TTTTTTT..",
    ".....TTT..",
]


def snow(frame):
    l = Layer()
    rows = [r for r in SNOW]
    rows[7] = "dOOOOOO" + ("SSS" if frame == 0 else "S..")
    if frame == 1:
        rows[6] = ".dOOOO.SS."
    l.art(27, 74, rows, {"H": "hair", "S": "skin", "K": "ink", "G": "frame", "L": "lens", "O": "hoodie", "d": "hoodiedk", "T": "trouser"})
    l.rect(28, 86, 5, 2, "wooddk")  # stool
    return l


def screen_glow():
    l = Layer()
    for k in range(5):
        l.dot(42 + (4 - k) // 3, 75 + k, "glass")
    return l


def scroll(stage):
    """The spec, unrolling on the wall behind Snow. stage 1-3."""
    l = Layer()
    h = [0, 4, 8, 12][stage]
    l.rect(12, 71, 11, 1, "thatch")
    l.rect(13, 72, 9, h, "paper")
    for k in range(1, h - 1, 2):
        l.rect(14, 72 + k, [7, 5, 6, 4, 7, 5][k // 2], 1, "wood")
    l.rect(12, 72 + h, 11, 1, "thatch")
    return l


def agent(colour, frame):
    l = Layer()
    legs = [".a..a...", "..aa...."][frame]
    l.art(0, 6, ["A......A", "A.AAAA.A", "AAEAAEAA", ".AAAAAA.", "..dddd..", "..AAAA..", legs], {"A": colour, "E": "eye", "a": colour, "d": "adk"})
    return l


def crate():
    l = Layer()
    l.art(0, 0, ["BBBBBBBB", "BbBBBBbB", "BBbBBbBB", "BBBbbBBB", "BBbBBbBB", "BBBBBBBB"], {"B": "crate", "b": "cratedk"})
    return l


def guard():
    l = Layer()
    l.art(0, 0, ["..UUUU..", ".UUUUUU.", "..SSSS..", "..KSKS..", "..SSSS..", ".UUUUUU.", "UUUUUUUU", "U.UUUU.U", "..UUUU..", "..T..T..", "..T..T.."],
          {"U": "uniform", "S": "skin", "K": "ink", "T": "uniformdk"})
    l.rect(1, 1, 6, 1, "uniformdk")
    l.rect(1, 8, 6, 1, "uniformdk")
    return l


def lens():
    l = Layer()
    l.art(0, 0, [".##..", "#GG#.", "#GG#.", ".###.", "....#"], {"#": "metaldk", "G": "glass"})
    return l


def stamp(ok):
    l = Layer()
    c = "ok" if ok else "no"
    l.rect(0, 0, 11, 10, "paper")
    l.rect(4, 10, 3, 1, "paper")
    l.dot(5, 11, "paper")
    if ok:
        for x, y in [(2, 5), (3, 6), (4, 7), (5, 6), (6, 5), (7, 4), (8, 3), (2, 4), (3, 5), (4, 6), (5, 5), (6, 4), (7, 3), (8, 2)]:
            l.dot(x, y, c)
    else:
        for k in range(6):
            for dx in (0, 1):
                l.dot(2 + k + dx, 2 + k, c)
                l.dot(8 - k + dx - 1, 2 + k, c)
    return l


# ---------------------------------------------------------------- the story, in seconds
X0, XG = 52, 122                      # beside the desk; where they stop, just before the gate
SPEED = 44.0


def walk(a, b):
    return abs(b - a) / SPEED


def build_timeline():
    """Per agent: list of (time, x, facing) plus the events that belong to it."""
    t = {}
    # 1: straight through to the observatory
    s = 1.5
    g = s + walk(X0, XG)
    t["a1"] = dict(keys=[(s, X0), (g, XG), (g + 0.7, XG), (g + 0.7 + walk(XG, 192), 192)], show=s, drop=g + 0.7 + walk(XG, 192), ok=[g], no=[], turn=[])
    # 2: refused once, goes back, fixed, then through to the warung
    s = 2.9
    g = s + walk(X0, XG)
    back = g + 0.9 + walk(XG, X0)
    again = back + 1.0
    g2 = again + walk(X0, XG)
    t["a2"] = dict(keys=[(s, X0), (g, XG), (g + 0.9, XG), (back, X0), (again, X0), (g2, XG), (g2 + 0.7, XG), (g2 + 0.7 + walk(XG, 238), 238)],
                   show=s, drop=g2 + 0.7 + walk(XG, 238), ok=[g2], no=[g], turn=[(g + 0.9, back)], rework=(back, again))
    # 3: straight through to the server shed
    s = 4.4
    g = s + walk(X0, XG) + 0.15
    t["a3"] = dict(keys=[(s, X0), (g, XG), (g + 0.7, XG), (g + 0.7 + walk(XG, 293), 293)], show=s, drop=g + 0.7 + walk(XG, 293), ok=[g], no=[], turn=[])
    return t


def pct(s):
    return f"{max(0.0, min(100.0, s / LOOP * 100)):.3f}%"


def legs(keys):
    """Splits each walk where the ground changes height: (from time, to time, from x, to x, ground y)."""
    out = [(0.0, keys[0][0], keys[0][1], keys[0][1], surface(keys[0][1]))]
    for (t0, x0), (t1, x1) in zip(keys, keys[1:]):
        if x0 == x1:
            out.append((t0, t1, x0, x1, surface(x0)))
            continue
        step, at = (1 if x1 > x0 else -1), x0
        per = (t1 - t0) / abs(x1 - x0)
        for x in range(x0 + step, x1 + step, step):
            if x == x1 or surface(x) != surface(at):
                ta, tb = t0 + abs(at - x0) * per, t0 + abs(x - x0) * per
                out.append((ta, tb, at, x, surface(at)))
                at = x
    return out


def where(keys, t):
    """Where an agent is at time t: (left x, ground y under it)."""
    for t0, t1, x0, x1, y in legs(keys):
        if t0 <= t < t1:
            x = x0 if x0 == x1 else x0 + int((t - t0) / (t1 - t0) * abs(x1 - x0)) * (1 if x1 > x0 else -1)
            return x, y
    return keys[-1][1], surface(keys[-1][1])


def check():
    """Walks every agent through the whole loop and fails on any wrong step."""
    tl, bad = build_timeline(), []
    for aid, a in tl.items():
        keys = a["keys"]
        seen, prev, t = [], None, a["show"]
        while t < a["drop"]:
            x, y = where(keys, t)
            if y != surface(x):
                bad.append(f"{aid} at {t:.2f}s: x={x} stands at {y}, the ground there is {surface(x)}")
            if prev and abs(x - prev[0]) > 1:
                bad.append(f"{aid} at {t:.2f}s jumps {abs(x - prev[0])}px")
            if prev and abs(y - prev[1]) > 2:
                bad.append(f"{aid} at {t:.2f}s drops {abs(y - prev[1])}px at once")
            if prev is None or y != prev[1]:
                seen.append(y)
            prev, t = (x, y), t + 0.005
        down = [FLOOR] + [s[1] for s in STAIRS] + [G]
        want = down + (down[::-1][1:] + down[1:] if a["no"] else [])
        if seen != want:
            bad.append(f"{aid} stands on {seen}, expected {want}")
        for s in a["ok"] + a["no"]:
            x, _ = where(keys, s + 0.1)
            if x + AGENT_W > GATE_LEFT:
                bad.append(f"{aid} is checked at x={x}, already inside the gate")
        passed = a["show"]
        while where(keys, passed)[0] <= XG:
            passed += 0.005
        if passed < max(a["ok"]) + 0.69:  # the tick shows 0.2 s after arrival; the walk resumes at 0.7 s
            bad.append(f"{aid} goes through before it is approved")
        centre, (d0, d1) = keys[-1][1] + AGENT_W / 2, DOORS[aid]
        if not d0 <= centre <= d1:
            bad.append(f"{aid} ends at centre {centre}, its door is {d0}-{d1}")
        if a["drop"] > LOOP - 1.5:
            bad.append(f"{aid} arrives at {a['drop']:.1f}s, too late to be seen")
        print(f"{aid}: leaves {a['show']:.1f}s, stands on {seen}, arrives {a['drop']:.1f}s at x={keys[-1][1]}")
    gate = sorted((s, s + (0.9 if s in a["no"] else 0.7), aid) for aid, a in tl.items() for s in a["ok"] + a["no"])
    for (_, e, p1), (s, _, p2) in zip(gate, gate[1:]):
        if s < e:
            bad.append(f"{p1} and {p2} are at the gate together")
    print("gate order: " + ", ".join(f"{aid} {'no' if s in tl[aid]['no'] else 'ok'} {s:.1f}s" for s, _, aid in gate))
    print("\n".join("WRONG: " + b for b in bad[:12]) or "path ok: every step is on the ground, every stop and door is right")
    return not bad


def onoff(name, spans):
    """Keyframes: visible only inside the (from, to) spans, with hard cuts."""
    k = ["0%{opacity:0}"]
    for a, b in sorted(spans):
        k += [f"{pct(a - 0.01)}{{opacity:0}}", f"{pct(a)}{{opacity:1}}", f"{pct(b)}{{opacity:1}}", f"{pct(b + 0.01)}{{opacity:0}}"]
    k.append("100%{opacity:0}")
    return f"@keyframes {name}{{{''.join(k)}}}"


def compose(pal, freeze=None):
    tl = build_timeline()
    end = LOOP - 0.5
    css, body = [], [sky(pal), world().svg(pal)]

    def add(cls, inner, extra=""):
        body.append(f'<g class="{cls}"{extra}>{inner}</g>')

    # lights
    for cls, layers, agent_id in [("lo", lit_observatory().svg(pal), "a1"), ("lw", lit_warung().svg(pal), "a2"), ("ls", leds(0).svg(pal), "a3")]:
        css.append(onoff(cls, [(tl[agent_id]["drop"], end)]) + f".{cls}{{animation:{cls} {LOOP}s step-end infinite}}")
        inner = layers
        if cls == "ls":
            inner += f'<g class="bl">{leds(1).svg(pal)}</g>'
        if cls == "lw":
            n = note().svg(pal)
            inner += "".join(f'<g transform="translate({x} {y})"><g class="nt" style="animation-delay:{d}s">{n}</g></g>' for x, y, d in [(229, 64, 0), (243, 60, -0.8), (253, 65, -1.6)])
        add(cls, inner)
    css.append("@keyframes bl{0%{opacity:1}50%{opacity:0}}.bl{animation:bl .9s step-end infinite}")
    css.append("@keyframes nt{0%{transform:translate(0,4px);opacity:0}20%{opacity:1}80%{opacity:1}100%{transform:translate(2px,-12px);opacity:0}}.nt{animation:nt 2.4s steps(8) infinite}")

    # Snow typing, and the spec
    css.append("@keyframes fa{0%{opacity:1}50%{opacity:0}}@keyframes fb{0%{opacity:0}50%{opacity:1}}.fa{animation:fa .44s step-end infinite}.fb{animation:fb .44s step-end infinite}")
    body.append(f'{screen_glow().svg(pal)}<g class="fa">{snow(0).svg(pal)}</g><g class="fb">{snow(1).svg(pal)}</g>')
    back, again = tl["a2"]["rework"]
    for i, (a, b) in enumerate([(0.15, 0.55), (0.55, 0.95), (0.95, 2.6)], 1):
        spans = [(a, b)]
        rework = [(back, back + 0.3), (back + 0.3, back + 0.6), (back + 0.6, again + 0.5)][i - 1]
        css.append(onoff(f"s{i}", spans + [rework]) + f".s{i}{{animation:s{i} {LOOP}s step-end infinite}}")
        add(f"s{i}", scroll(i).svg(pal))

    # agents
    for aid in ("a3", "a2", "a1"):
        a = tl[aid]
        k = []
        for i, (t0, t1, x0, x1, y) in enumerate(legs(a["keys"])):
            n = max(1, abs(x1 - x0))
            k.append(f"{'0%' if i == 0 else pct(t0)}{{transform:translate({x0}px,{y}px);animation-timing-function:{'steps(%d)' % n if x0 != x1 else 'step-end'}}}")
            if x0 != x1:
                k.append(f"{pct(t1 - 0.002)}{{transform:translate({x1}px,{y}px);animation-timing-function:step-end}}")
        k.append(f"{pct(a['keys'][-1][0])},100%{{transform:translate({a['keys'][-1][1]}px,{surface(a['keys'][-1][1])}px)}}")
        spans = [(a["show"], a["drop"])]
        css.append(f"@keyframes {aid}x{{{''.join(k)}}}.{aid}x{{animation:{aid}x {LOOP}s linear infinite}}")
        css.append(onoff(f"{aid}v", spans) + f".{aid}v{{animation:{aid}v {LOOP}s step-end infinite}}")
        bot = f'<g class="fa">{agent(aid, 0).svg(pal)}</g><g class="fb">{agent(aid, 1).svg(pal)}</g>{crate().svg(pal)}'
        body.append(f'<g class="{aid}v"><g class="{aid}x"><g transform="translate(0 -13)">{bot}</g></g></g>')

    # the reviewer
    checks = [(t, t + 0.7) for a in tl.values() for t in a["ok"]] + [(t, t + 0.9) for a in tl.values() for t in a["no"]]
    body.append(f'<g transform="translate(141 {G - 11})">{guard().svg(pal)}</g>')
    css.append(onoff("ln", checks) + f".ln{{animation:ln {LOOP}s step-end infinite}}")
    body.append(f'<g class="ln"><g transform="translate(134 {G - 13})">{lens().svg(pal)}</g></g>')
    for cls, ok, times in [("ok", True, [t for a in tl.values() for t in a["ok"]]), ("no", False, [t for a in tl.values() for t in a["no"]])]:
        css.append(onoff(cls, [(t + 0.2, t + (0.8 if ok else 1.0)) for t in times]) + f".{cls}{{animation:{cls} {LOOP}s step-end infinite}}")
        body.append(f'<g class="{cls}"><g transform="translate(120 {G - 27})">{stamp(ok).svg(pal)}</g></g>')

    # people who ask for less motion get the finished scene, still
    css.append("@media (prefers-reduced-motion:reduce){*{animation:none!important}.lo,.lw,.ls,.s3{opacity:1}.a1v,.a2v,.a3v,.ln,.ok,.no,.s1,.s2,.fb,.nt{opacity:0}}")
    if freeze is not None:
        css.append(f"*{{animation-play-state:paused!important;animation-delay:-{freeze}s!important}}")

    title = ("Pixel-art night scene in Ipoh: Wan Aqil writes a spec in a workshop, small robots carry crates to a review gate, "
             "one is sent back and fixed, and the buildings along the road light up one by one. The last one is still under construction.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * 4}" height="{H * 4}" shape-rendering="crispEdges" fill="none" role="img">'
            f"<title>{title}</title><style>{''.join(css)}</style>{''.join(body)}</svg>\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--at", type=float, nargs="*", help="freeze at these seconds (for checking)")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets"))
    ap.add_argument("--check", action="store_true", help="prove the walking path is right, then stop")
    args = ap.parse_args()
    if args.check:
        raise SystemExit(0 if check() else 1)
    os.makedirs(args.out, exist_ok=True)
    for name, pal in (("night", NIGHT), ("day", DAY)):
        for t in args.at or [None]:
            path = os.path.join(args.out, f"scene-{name}{'' if t is None else f'-{t}'}.svg")
            svg = compose(pal, t)  # build fully first: a failed build must never leave an empty file behind
            with open(path + ".tmp", "w", encoding="utf-8") as fh:
                fh.write(svg)
            os.replace(path + ".tmp", path)
            print(f"{path}  {os.path.getsize(path) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
