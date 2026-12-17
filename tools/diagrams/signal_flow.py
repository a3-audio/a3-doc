# SPDX-FileCopyrightText: 2026 Raphael Eismann
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Draws src/user/pics_user/a3-signal-flow.svg: from the players to the speakers.

Left to right in the look of the 2022 draw.io signal flow (see diagram_style.py).
The facts are those of the hand-written SVG it replaces; change them here, not in the SVG.

Run from the repository root:  python3 tools/diagrams/signal_flow.py
"""

import sys

from diagram_style import Block, draw_block, elbow, finish, canvas, wire, wire_label, BLACK

PATH = "src/user/pics_user/a3-signal-flow.svg"
WIDTH, HEIGHT = 1200, 880

C1, C2, C3, C4, C5 = 16, 256, 502, 784, 1004
W1, W2, W3, W4, W5 = 192, 196, 232, 172, 180


def blocks():
    players = Block(C1, 70, W1, "Players", "input",
                    ["CDJ", "turntable", "laptop", ("sec", "in stereo"), "audio interface"])
    deck_a = Block(C1, players.bottom + 40, W1, "StemDeck A", "input",
                   ["on the Core", "four stems"])
    decks_bcd = Block(C1, deck_a.bottom + 40, W1, "StemDeck B–D", "input",
                      ["other machines", "AES67 network"])

    desk = Block(C2, 70, W2, "A³ desk\n4 channels", "input",
                 [("sec", "input"), "ST or deck A–D", ("flow",),
                  ("sec", "processing"), "TRIM", "EQ", "FX filter", "fader", ("flow",),
                  ("sec", "sends"), "AUX-Send", "CUE"])

    stereo = Block(C3, 70, W3, "Stereo channel\nST", "input",
                   [("sec", "3D"), "3d, FREQ, Q", "cut one band", ("flow",),
                    "band moves on", "A³ Motion's path", "rest: all around"])
    deck = Block(C3, stereo.bottom + 40, W3, "Deck channel\nA to D", "input",
                 [("sec", "3D"), "StemDeck placed", "the four stems", "all around",
                  ("sec", "actions"), "ORBIT, PING", "RISE, SCAT", "move a stem"])

    room = Block(C4, 70, W4, "Room mix\nB-format", "input",
                 ["every sound", "with its", "direction", ("sec", "speakers"), "not yet"])
    fx_return = Block(C4, room.bottom + 50, W4, "FX RETURN", "input",
                      ["how loud the", "echoes come", "back"])
    delay = Block(C4, fx_return.bottom + 40, W4, "Delay", "input",
                  ["echoes in", "time with", "the beat"])

    master = Block(C5, 30, W5, "MASTER", "pa",
                   ["main decoder", ("sec", "heard on"), "PA speakers"])
    booth = Block(C5, master.bottom + 30, W5, "BOOTH", "booth",
                  ["booth decoder", ("sec", "heard on"), "booth speakers"])
    rec = Block(C5, booth.bottom + 30, W5, "REC", "phones",
                ["room folded to", "phone stereo", ("sec", "kept on"), "USB stick, disk"])
    phones = Block(C5, rec.bottom + 30, W5, "PHONES", "phones",
                   ["cue and mix,", "folded to", "phone stereo", ("sec", "heard on"), "headphones"])
    return locals()


def wires(ctx, b):
    # what plays, into the desk's input row
    into_desk = b["desk"].left_port("ST or deck A–D")
    for source in ("players", "deck_a", "decks_bcd"):
        wire(ctx, elbow(b[source].right_port(), into_desk, C2 - 24))

    # the desk into the two kinds of channel
    out_of_desk = b["desk"].right_port("fader")
    wire(ctx, elbow(out_of_desk, b["stereo"].left_port(), C3 - 26))
    wire(ctx, elbow(out_of_desk, b["deck"].left_port(), C3 - 26))

    # both into the room mix
    into_room = b["room"].left_port()
    wire(ctx, elbow(b["stereo"].right_port(), into_room, C4 - 28))
    wire(ctx, elbow(b["deck"].right_port(), into_room, C4 - 28))

    # the AUX-Sends to the delay, its echoes back through FX RETURN
    aux_from = b["deck"].right_port("move a stem")
    wire(ctx, elbow(aux_from, b["delay"].left_port(), C4 - 18), kind="send")
    wire_label(ctx, C4 + 6, aux_from[1] + 4, "AUX-Sends", size=21)
    wire(ctx, [b["delay"].top_mid, (b["delay"].top_mid[0], b["fx_return"].bottom)])
    wire(ctx, [b["fx_return"].top_mid, (b["fx_return"].top_mid[0], b["room"].bottom)])

    # the room mix to three outputs
    out_of_room = b["room"].right_port()
    for output in ("master", "booth", "rec"):
        wire(ctx, elbow(out_of_room, b[output].left_port(), C5 - 26))

    # CUE runs round the bottom to PHONES
    cue = b["desk"].right_port("CUE")
    below = HEIGHT - 70
    to_phones = b["phones"].left_port()
    wire(ctx, [cue, (C2 + W2 + 16, cue[1]), (C2 + W2 + 16, below), (C5 - 14, below),
               (C5 - 14, to_phones[1]), to_phones], kind="send")
    wire_label(ctx, C4 + 6, below - 16, "CUE", size=21)


def legend(ctx):
    y = HEIGHT - 26
    wire(ctx, [(C1, y), (C1 + 60, y)])
    wire_label(ctx, C1 + 72, y, "the sound you hear", size=21)
    wire(ctx, [(C1 + 300, y), (C1 + 360, y)], kind="send")
    wire_label(ctx, C1 + 372, y, "the sends: to the delay, to the headphones", size=21)


def main(path=PATH):
    surface, ctx = canvas(path, WIDTH, HEIGHT, scale=1.0 if path.endswith(".svg") else 2.0)
    b = blocks()
    for block in b.values():
        draw_block(ctx, block)
    wires(ctx, b)
    legend(ctx)
    wire_label(ctx, C1, 30, "A³ signal flow", BLACK, size=30)
    finish(surface, path, "A³ signal flow: from the players to the speakers", "signal_flow.py")


if __name__ == "__main__":
    main(*sys.argv[1:2])
