#!/usr/bin/env python3
"""Draws the character card for the profile README, in the banner's pixel style (night and day).

    python3 tools/build_sheet.py            -> assets/sheet-night.svg, assets/sheet-day.svg
    python3 tools/build_sheet.py --still    -> same, but with the bars already full (for checking)

Levels are Snow's own rating on the scale agreed 2026-12-22; every proof comes from the fact bank.
The bars fill once when the page loads; people who ask for less motion see them full at once.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_scene  # noqa: E402
from build_scene import DAY, FONT, NIGHT, Layer  # noqa: E402  (same palette and pixel type as the banner)

FONT.update({
    "D": ["###.", "#..#", "#..#", "#..#", "#..#", "#..#", "###."],
    "E": ["####", "#...", "#...", "###.", "#...", "#...", "####"],
    "F": ["####", "#...", "#...", "###.", "#...", "#...", "#..."],
    "G": [".###", "#...", "#...", "#.##", "#..#", "#..#", ".###"],
    "J": ["..##", "...#", "...#", "...#", "...#", "#..#", ".##."],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#..#", "##.#", "##.#", "#.##", "#.##", "#..#", "#..#"],
    "O": [".##.", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
    "P": ["###.", "#..#", "#..#", "###.", "#...", "#...", "#..."],
    "Q": [".##.", "#..#", "#..#", "#..#", "#..#", "#.#.", ".#.#"],
    "R": ["###.", "#..#", "#..#", "###.", "#.#.", "#..#", "#..#"],
    "S": [".###", "#...", "#...", ".##.", "...#", "...#", "###."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#..#", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
    "V": ["#...#", "#...#", "#...#", ".#.#.", ".#.#.", "..#..", "..#.."],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["####", "...#", "..#.", ".#..", "#...", "#...", "####"],
    "h": ["#...", "#...", "###.", "#..#", "#..#", "#..#", "#..#"],
    "j": [".#", "..", ".#", ".#", ".#", ".#", ".#", ".#", "#."],
    "x": ["", "", "#..#", "#..#", ".##.", "#..#", "#..#"],
    "y": ["", "", "#..#", "#..#", "#..#", "#..#", ".###", "...#", ".##."],
    "z": ["", "", "####", "...#", ".##.", "#...", "####"],
    "0": [".##.", "#..#", "#.##", "##.#", "#..#", "#..#", ".##."],
    "1": [".#.", "##.", ".#.", ".#.", ".#.", ".#.", "###"],
    "2": [".##.", "#..#", "...#", "..#.", ".#..", "#...", "####"],
    "3": ["###.", "...#", "...#", ".##.", "...#", "...#", "###."],
    "4": ["#..#", "#..#", "#..#", "####", "...#", "...#", "...#"],
    "5": ["####", "#...", "###.", "...#", "...#", "#..#", ".##."],
    "6": [".##.", "#...", "#...", "###.", "#..#", "#..#", ".##."],
    "7": ["####", "...#", "..#.", "..#.", ".#..", ".#..", ".#.."],
    "8": [".##.", "#..#", "#..#", ".##.", "#..#", "#..#", ".##."],
    "9": [".##.", "#..#", "#..#", ".###", "...#", "...#", ".##."],
    ":": ["", "", "#", "", "", "#", ""],
    ".": ["", "", "", "", "", "", "#"],
    ",": ["", "", "", "", "", "", "#", "#"],
    "'": ["#", "#", "", "", "", "", ""],
    "+": ["", "", ".#.", "###", ".#.", "", ""],
    "%": ["##..#", "##..#", "...#.", "..#..", ".#...", "#..##", "#..##"],
    "(": [".#", "#.", "#.", "#.", "#.", "#.", ".#"],
    ")": ["#.", ".#", ".#", ".#", ".#", ".#", "#."],
    "/": ["...#", "...#", "..#.", "..#.", ".#..", ".#..", "#..."],
    " ": ["..", "", "", "", "", "", ""],
})

STATS = [  # (name, level out of 10); Linux and CI/CD added 2026-12-22 (Snow: GitLab runner and GitHub Actions done before)
    ("Networks", 6),
    ("Linux", 6),
    ("Infrastructure", 6),
    ("CI/CD", 5),
    ("PHP and WordPress", 6),
    ("Python", 6),
    ("Testing", 7),
    ("AI agents", 7),
]
ACHIEVEMENTS = [  # (title, one line of proof)
    ("Race Condition Hunter", "50 processes, 1 slot: my test caught a MariaDB bug"),
    ("Bring Your Own ONT", "swapped two ISPs' fiber boxes for SFP GPON sticks"),
    ("Two Buildings, One Plan", "planned the office network and led the cabling"),
    ("Zero Data Lost", "the server's boot drive died: rebuilt, no files lost"),
    ("The Music Didn't Stop", "YouTube broke the bot: the fix shipped that week"),
    ("Upstream", "opened a pull request to an open-source AI project"),
]
QUESTS = [  # (status, quest): only quests Snow committed to on 2026-12-22; status words, never percentages
    ("In progress", "CI/CD: tests and releases for Last Call"),
    ("Next", "AWS, built with Terraform"),
    ("Next", "a small RAG project"),
]
IDENTITY = [  # drafted 2026-12-22 from the fact bank; Snow checks each line
    ("Class", "Full-stack engineer"),
    ("Origin", "Ipoh. Electronics, then networks"),
    ("Trait", "reads the logs first"),
    ("Gear", "MikroTik, Proxmox, Claude Code"),
    ("Speaks", "Malay, English, Mandarin (about HSK 1)"),
]
SIDE_QUESTS = [  # small things built for the people around him (fact bank / memory; Snow agreed 2026-12-22)
    ("Kutub", "a book tracker that found the same book 72% cheaper"),
    ("Jukebox panel", "extra players for the office party jukebox"),
]
LEGEND = "5-6 shipped, relied on   7-8 designed, hardened   9-10 can teach"

# A bigger Snow, drawn from his GitHub avatar: messy black hair, round glasses, dark hoodie.
PORTRAIT = [
    ".......HH..HHH.......",
    ".....HHHHHHHHHHH.....",
    "...HHHHHhHHHHHHHHH...",
    "..HHHHHhHHHHHhHHHHH..",
    "..HHHHHHHHHHHHHHHHHH.",
    ".HHHHSSSSHHHHSSSHHHH.",
    ".HHHSSSSSSSSSSSSSHHH.",
    ".HHSSSSSSSSSSSSSSSHH.",
    ".HHGGGGGSSSSGGGGGSH..",
    ".HGLlLLGGGGGLlLLGSS..",
    ".HGLKLLGSSSGLKLLGSs..",
    ".HGLLLLGSSSGLLLLGSs..",
    "..SGGGGGSSSSGGGGGSs..",
    "..SSSSSSSSsSSSSSSSs..",
    "..sSSSSSSSsSSSSSSs...",
    "...SSSSSSSSSSSSSSs...",
    "...sSSSSMMMMSSSSs....",
    "....sSSSSSSSSSSs.....",
    ".....sSSSSSSSSs......",
    "....dOOsSSSSsOOd.....",
    "..dOOOOOdSSdOOOOOd...",
    ".dOOOOOOOdddOOOOOOd..",
    "dOOOOwOOOOOOOOwOOOOd.",
    "dOOOOwOOOOOOOOwOOOOd.",
    "dOOOOOOOOOOOOOOOOOOd.",
]
PORTRAIT_KEY = {"H": "hair", "h": "hairhi", "S": "skin", "s": "skinsh", "G": "frame", "L": "lens", "l": "glint", "K": "ink",
                "M": "mouth", "O": "hoodie", "d": "hoodiedk", "w": "string"}
ALSO = "Also worked with: Rust, TypeScript, SvelteKit, Laravel, Docker, PostgreSQL"

W = 360
PAD = 10
SEG_W, SEG_H, SEGS = 18, 6, 10
BAR_X = 108


def width(s):
    return sum(max(len(r) for r in FONT[ch]) + 1 for ch in s) - 1


def trophy(l, x, y):
    l.art(x, y, ["#.###.#", "#.###.#", ".#####.", "..###..", "...#...", "..###..", ".#####."], {"#": "lit"})
    l.dot(x + 3, y + 1, "lithi")


def frame(l, h):
    for i, c in enumerate(("thatchdk", "thatch", "sky1")):  # a two-tone menu border, like an old RPG text box
        l.rect(i, i, W - 2 * i, 1, c)
        l.rect(i, h - 1 - i, W - 2 * i, 1, c)
        l.rect(i, i, 1, h - 2 * i, c)
        l.rect(W - 1 - i, i, 1, h - 2 * i, c)
    for x, y in ((0, 0), (W - 1, 0), (0, h - 1), (W - 1, h - 1)):
        l.dot(x, y, "corner")


PORTRAIT_PAL = {"hairhi": "#3a3350", "skinsh": "#c98d6c", "glint": "#ffffff", "mouth": "#9c5b4f", "string": "#cfc9f2"}
CARD_DAY = {"page": "#ffffff", "lit": "#b0571e", "lithi": "#ffcb6b", "label": "#1f2a52", "off": "#c9dbe2", "sky0": "#eef6f4", "sky1": "#dcecea", "sky2": "#a9c6cf"}


def compose(pal, still=False):
    top = 84  # the identity block: portrait on the left, who-is-this on the right
    rows_y = top + 30
    legend_y = rows_y + len(STATS) * 13 + 1
    ach_head = legend_y + 18
    ach_y = ach_head + 16
    quest_head = ach_y + len(ACHIEVEMENTS) * 20 + 6
    quest_y = quest_head + 16
    side_head = quest_y + len(QUESTS) * 12 + 6
    side_y = side_head + 16
    also_y = side_y + len(SIDE_QUESTS) * 12 + 6
    H = also_y + 20
    build_scene.H = H  # Layer clips to the module's canvas size, which is the banner's by default

    base = Layer()
    frame(base, H)
    # portrait in its own little frame
    px, py, box = PAD + 4, 10, 52
    base.rect(px, py, box, box, "thatch")
    base.rect(px + 1, py + 1, box - 2, box - 2, "sky1")
    for j, row in enumerate(PORTRAIT[: (box - 4) // 2]):  # drawn at 2x; head and shoulders fill the frame
        for i, ch in enumerate(row):
            if ch in PORTRAIT_KEY:
                base.rect(px + 5 + i * 2, py + 3 + j * 2, 2, 2, PORTRAIT_KEY[ch])
    ix = px + box + 8
    id_col = max(width(label) for label, _ in IDENTITY) + 6  # values line up after the longest label
    base.text(ix, py + 1, "Wan Aqil", "text", 2)
    for i, (label, value) in enumerate(IDENTITY):
        y = py + 21 + i * 10
        base.text(ix, y, label, "lit")
        base.text(ix + id_col, y, value, "text")

    base.text(PAD + 4, top + 11, "Stats", "lit")
    base.text(W - PAD - 4 - width("Lv 1-10"), top + 11, "Lv 1-10", "sub")
    for x in range(PAD + 4, W - PAD - 4):
        if x % 2 == 0:
            base.dot(x, top + 23, "sky2")

    filled = []
    for i, (name, lv) in enumerate(STATS):
        y = rows_y + i * 13
        base.text(PAD + 4, y, name, "text")
        for s in range(SEGS):
            base.rect(BAR_X + s * (SEG_W + 1), y, SEG_W, SEG_H + 1, "off")
        base.text(BAR_X + SEGS * (SEG_W + 1) + 6, y, f"Lv {lv}", "label")
        for s in range(lv):
            seg = Layer()
            seg.rect(BAR_X + s * (SEG_W + 1), y, SEG_W, SEG_H + 1, "lit")
            seg.rect(BAR_X + s * (SEG_W + 1), y, SEG_W, 1, "lithi")
            filled.append((0.25 + i * 0.12 + s * 0.06, seg))

    base.text(PAD + 4, legend_y, LEGEND, "sub")
    base.text(PAD + 4, ach_head, "Achievements", "lit")
    for x in range(PAD + 4, W - PAD - 4):
        if x % 2 == 0:
            base.dot(x, ach_head + 12, "sky2")
    for i, (title, proof) in enumerate(ACHIEVEMENTS):
        y = ach_y + i * 20
        trophy(base, PAD + 4, y + 1)
        base.text(PAD + 16, y, title, "text")
        base.text(PAD + 16, y + 10, proof, "sub")
    base.text(PAD + 4, quest_head, "Quests", "lit")
    for x in range(PAD + 4, W - PAD - 4):
        if x % 2 == 0:
            base.dot(x, quest_head + 12, "sky2")
    for i, (status, quest) in enumerate(QUESTS):
        y = quest_y + i * 12
        if status == "In progress":  # a play arrow: under way (a sword read as a tick, i.e. "done")
            base.art(PAD + 5, y, ["#.....", "###...", "#####.", "######", "#####.", "###...", "#....."], {"#": "lit"})
        else:  # an empty box, still to tick
            base.art(PAD + 4, y, ["#######", "#.....#", "#.....#", "#.....#", "#.....#", "#.....#", "#######"], {"#": "sub"})
        base.text(PAD + 16, y, status, "lit" if status == "In progress" else "sub")
        base.text(PAD + 16 + 62, y, quest, "text")
    base.text(PAD + 4, side_head, "Side quests", "lit")
    for x in range(PAD + 4, W - PAD - 4):
        if x % 2 == 0:
            base.dot(x, side_head + 12, "sky2")
    side_col = max(width(n) for n, _ in SIDE_QUESTS) + 8
    for i, (name, what) in enumerate(SIDE_QUESTS):
        y = side_y + i * 12
        base.art(PAD + 4, y, ["...#...", "..###..", "#######", ".#####.", "..###..", ".##.##.", ".#...#."], {"#": "lit"})  # a small star
        base.text(PAD + 16, y, name, "text")
        base.text(PAD + 16 + side_col, y, what, "sub")
    base.text(PAD + 4, also_y, ALSO, "sub")

    css = []
    pal = dict(pal, corner=pal.get("page", "#0d1117"))
    body = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="{pal["sky0"]}"/>', base.svg(pal)]
    for n, (delay, seg) in enumerate(filled):
        body.append(f'<g class="f" style="animation-delay:{delay:.2f}s">{seg.svg(pal)}</g>')
    if not still:
        css.append("@keyframes f{from{opacity:0}to{opacity:1}}.f{animation:f .01s step-end both}")
        css.append("@media (prefers-reduced-motion:reduce){.f{animation:none}}")

    longest = max(PAD + 16 + width(t) for _, t in ACHIEVEMENTS)
    assert longest < W - PAD, f"an achievement line is too long ({longest}px)"
    assert PAD + 4 + width(ALSO) < W - PAD, "the 'also worked with' line is too long"
    assert PAD + 4 + width(LEGEND) < W - PAD, f"the legend is too long ({PAD + 4 + width(LEGEND)}px)"
    assert max(PAD + 16 + max(width(n) for n, _ in SIDE_QUESTS) + 8 + width(w) for _, w in SIDE_QUESTS) < W - PAD, "a side quest line is too long"
    assert max(PAD + 4 + 52 + 8 + max(width(k) for k, _ in IDENTITY) + 6 + width(v) for _, v in IDENTITY) < W - PAD, "an identity line is too long"

    desc = "Character card for Wan Aqil. " + " ".join(f"{k}: {v}." for k, v in IDENTITY) + " Stats, self-rated from 1 to 10 (5-6 shipped and relied on, 7-8 designed and hardened, 9-10 can teach it): " + ", ".join(f"{n} {lv}" for n, lv in STATS) + ". Achievements: " + \
        "; ".join(f"{t}: {p}" for t, p in ACHIEVEMENTS) + ". Quests: " + "; ".join(f"{s}: {q}" for s, q in QUESTS) + ". Side quests: " + "; ".join(f"{n}, {w}" for n, w in SIDE_QUESTS) + ". " + ALSO + "."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * 4}" height="{H * 4}" shape-rendering="crispEdges" fill="none" role="img">'
            f"<title>{desc}</title><style>{''.join(css)}</style>{''.join(body)}</svg>\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--still", action="store_true")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets"))
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    for name, pal in (("night", dict(NIGHT, **PORTRAIT_PAL)), ("day", dict(DAY, **CARD_DAY, **PORTRAIT_PAL))):
        path = os.path.join(args.out, f"sheet-{name}.svg")
        svg = compose(pal, args.still)  # build fully first, then swap the file in
        with open(path + ".tmp", "w", encoding="utf-8") as fh:
            fh.write(svg)
        os.replace(path + ".tmp", path)
        print(f"{path}  {os.path.getsize(path) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
