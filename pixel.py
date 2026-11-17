#!/usr/bin/env python3
"""Workshop-and-watch floor pixel banner for Awesome Craft Cybersecurity. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


# 3x5 pixel font
F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["110", "111", "101", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    "Y": ["101", "101", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
.tw2{animation:tw 3.1s steps(2) infinite .8s}
.tw3{animation:tw 1.9s steps(2) infinite 1.4s}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.pulse{animation:pulse 1.4s steps(2) infinite}
@keyframes pulse{0%,100%{opacity:.45}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.sweep{animation:sweep 2.8s steps(4) infinite}
@keyframes sweep{0%,100%{opacity:.25}50%{opacity:1}}
</style>
"""

# Slate and iron workshop (original palette, not a product colourway)
wall = ["#101418", "#141c24", "#182028", "#1c2630", "#22303a", "#283640", "#2e3c48"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
r(0, 28, W, 6, "#0c1014")
r(0, 28, W, 1, "#3a4a48")

title = "CRAFT CYBER"
tx, ty = 26, 2


def glyph(ch, x, y, col="#e8e4dc"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8e4dc")

for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#7ec8c0", "#d4a574", "#8fbf90", "#7ea8b8"][i % 4]
    r(x, 8, 1, 1, col, cls)

r(2, 26, 96, 2, "#3a4a48")
r(2, 28, 96, 5, "#1a2220")
r(2, 28, 96, 1, "#5a6a60")

# Left: a shield cabinet on the bench
r(6, 13, 16, 13, "#1a2428")
r(6, 13, 16, 1, "#7ec8c0")
# shield body
r(10, 16, 8, 8, "#243038")
r(11, 17, 6, 1, "#7ec8c0")
r(12, 18, 4, 4, "#1c2a30")
r(13, 19, 2, 2, "#8fbf90", "glow")
r(10, 16, 1, 7, "#3a4a50")
r(17, 16, 1, 7, "#3a4a50")
r(11, 23, 6, 1, "#3a4a50")

# pipe into the centre scope
r(22, 20, 8, 1, "#6a7a80")

# Centre: a packet scope with a sweeping scan
r(30, 14, 36, 12, "#152026")
r(30, 14, 36, 1, "#7ea8b8")
r(32, 16, 32, 8, "#0e161c")
# grid
r(32, 19, 32, 1, "#1c2a32")
r(48, 16, 1, 8, "#1c2a32")
# waveform
r(34, 20, 2, 1, "#7ec8c0", "led")
r(36, 18, 2, 1, "#7ec8c0", "led2")
r(38, 17, 2, 1, "#8fbf90", "sweep")
r(40, 19, 2, 1, "#7ec8c0")
r(42, 21, 2, 1, "#d4a574", "led3")
r(44, 20, 2, 1, "#7ec8c0")
r(46, 18, 2, 1, "#7ec8c0", "led")
r(48, 17, 2, 1, "#8fbf90", "glow2")
r(50, 19, 2, 1, "#7ec8c0")
r(52, 18, 2, 1, "#7ec8c0", "led2")
r(54, 20, 2, 1, "#d4a574")
r(56, 21, 2, 1, "#7ec8c0", "led3")
r(58, 19, 2, 1, "#7ec8c0")
r(60, 18, 2, 1, "#8fbf90", "sweep")

# pipe to the right board
r(66, 20, 8, 1, "#6a7a80")

# Right: a log board with a lock and alert lamps
r(74, 13, 20, 13, "#182028")
r(74, 13, 20, 1, "#d4a574")
# lock body
r(76, 16, 5, 6, "#2a2420")
r(77, 17, 3, 1, "#d4a574")
r(78, 18, 1, 2, "#8fbf90", "glow")
r(77, 20, 3, 1, "#d4a574")
# log lines
r(83, 16, 9, 1, "#7ea8b8", "led")
r(83, 18, 7, 1, "#8fbf90", "led2")
r(83, 20, 9, 1, "#d4a574", "led3")
r(83, 22, 5, 1, "#4a5560")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#d6c7a1">'
    f"&gt; authorized testing only"
    f'<tspan class="blink">_</tspan></text>'
)


svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)

dest = Path(__file__).resolve().parent / "assets" / "craft-cybersecurity.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
