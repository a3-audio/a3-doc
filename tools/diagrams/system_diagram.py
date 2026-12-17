# SPDX-FileCopyrightText: 2026 Raphael Eismann
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Draws the two "what is connected to what" pictures of the A3 system.

Left to right in the look of the 2022 draw.io signal flow (see diagram_style.py):
control above (OSC, red), sound below (black).

- now:  src/user/pics_user/a3-connecting-diagram.png, the facts of the Figma
        picture it replaces (see connecting_diagram.py for that one's last edit).
- 2022: src/drawio/a3_systen_symbol_signalflow.png, the facts of the draw.io file
        beside it (PoE switch, a subwoofer output, no StemDeck).

Run from the repository root:
  python3 tools/diagrams/system_diagram.py [now|2022] [out.png|out.svg]
"""

import sys

from diagram_style import Block, draw_block, elbow, finish, canvas, wire, wire_label, BLACK, OSC_LINE

VARIANTS = {
    "now": {
        "path": "src/user/pics_user/a3-connecting-diagram.png",
        "switch": ("network switch", "Ethernet"),
        "stemdeck": True,
        "deck_label": None,
        "outputs": [("Headphones", "phones", None), ("Booth", "booth", None),
                    ("PA sound system", "pa", None)],
    },
    "2022": {
        "path": "src/drawio/a3_systen_symbol_signalflow.png",
        "switch": ("PoE Ethernet", "switch"),
        "stemdeck": False,
        "deck_label": "Stereo",
        "outputs": [("Headphones", "phones", "Stereo"), ("Subwoofer", "pa", "Mono"),
                    ("PA", "pa", "n speaker"), ("Booth", "booth", "n speaker")],
    },
}

WIDTH, HEIGHT = 1000, 670
C1, C2, C3 = 30, 380, 750
W1, W2, W3 = 220, 240, 220


def blocks(v):
    b = {}
    b["mixer"] = Block(C1, 70, W1, "A³ Mixer", "osc", ["4-channel mixer"])
    b["switch"] = Block(C2, 70, W2, v["switch"][0], "osc", [v["switch"][1]])
    b["motion"] = Block(C3, 70, W3, "A³ Motion", "osc", ["motion sampler"])
    core_rows = ["AES67", "digital audio"] if v["stemdeck"] else ["digital audio"]
    b["core"] = Block(C2, 230, W2, "A³ Core", "speaker", core_rows)
    if v["stemdeck"]:
        title_h = Block(0, 0, 0, "x", "input", []).title_h
        b["stemdeck"] = Block(C1, b["core"].row_mid(0) - title_h / 2, W1, "StemDeck", "input", ["up to 4"])
    b["hardware"] = Block(C2, 400, W2, "audio hardware", "speaker",
                          [("sec", "input"), "8 in", ("sec", "output"), "n out"])
    b["decks"] = Block(C1, 400, W1, "DJ decks", "input", [f"DJ-Deck {i}" for i in range(1, 5)])
    first, last = 400, b["hardware"].bottom - Block(0, 0, 0, "x", "pa", []).title_h + 20
    step = (last - first) / (len(v["outputs"]) - 1)
    for i, (title, family, _) in enumerate(v["outputs"]):
        b[title] = Block(C3, first + i * step, W3, title, family, [])
    return b


def wires(ctx, b, v):
    # control: everything talks OSC through the switch
    wire(ctx, [b["mixer"].right_port(), b["switch"].left_port()], kind="osc", both_ends=True)
    wire(ctx, [b["motion"].left_port(), b["switch"].right_port()], kind="osc", both_ends=True)
    wire(ctx, [b["switch"].bottom_mid, b["core"].top_mid], kind="osc", both_ends=True)
    for x in (C1 + W1 + 65, C2 + W2 + 65):
        wire_label(ctx, x, 68, "OSC", OSC_LINE, align="center")
    wire_label(ctx, C2 + W2 / 2 + 10, (b["switch"].bottom + b["core"].y) / 2, "OSC", OSC_LINE)

    if v["stemdeck"]:
        aes67 = b["core"].left_port("AES67")
        wire(ctx, elbow(b["stemdeck"].right_port(), aes67, C2 - 60))
        wire_label(ctx, (C1 + W1 + C2) / 2, aes67[1] - 18, "AES67", align="center")

    # Core and the audio hardware, both ways
    wire(ctx, [b["core"].bottom_mid, b["hardware"].top_mid], both_ends=True)
    wire_label(ctx, C2 + W2 / 2 + 10, (b["core"].bottom + b["hardware"].y) / 2, "digital audio")

    # the DJ decks in, the room out
    into = b["hardware"].left_port("8 in")
    for i in range(1, 5):
        start = b["decks"].right_port(f"DJ-Deck {i}")
        wire(ctx, elbow(start, into, C2 - 50))
        if v["deck_label"]:
            wire_label(ctx, start[0] + 8, start[1] - 12, v["deck_label"], size=17)
    out = b["hardware"].right_port("n out")
    for title, _, label in v["outputs"]:
        end = b[title].left_port()
        wire(ctx, elbow(out, end, C3 - 110))
        if label:
            wire_label(ctx, C3 - 102, end[1] - 12, label, size=17)


def legend(ctx):
    y = HEIGHT - 26
    wire(ctx, [(C1, y), (C1 + 60, y)])
    wire_label(ctx, C1 + 72, y, "sound", size=19)
    wire(ctx, [(C1 + 200, y), (C1 + 260, y)], kind="osc")
    wire_label(ctx, C1 + 272, y, "control (OSC)", OSC_LINE, size=19)


def main(variant="now", path=None):
    v = VARIANTS[variant]
    path = path or v["path"]
    surface, ctx = canvas(path, WIDTH, HEIGHT, scale=1.0 if path.endswith(".svg") else 2.0)
    b = blocks(v)
    for block in b.values():
        draw_block(ctx, block)
    wires(ctx, b, v)
    legend(ctx)
    wire_label(ctx, C1, 30, "A³ system: what is connected to what", BLACK, size=28)
    finish(surface, path, "A³ system: what is connected to what", "system_diagram.py")


if __name__ == "__main__":
    main(*sys.argv[1:3])
