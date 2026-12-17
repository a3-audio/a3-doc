# SPDX-FileCopyrightText: 2026 Raphael Eismann
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Shared drawing style for the A3 docs diagrams, drawn with pycairo.

The look follows the draw.io signal-flow diagram of 2022: cream paper,
coloured blocks with a bold header, white section rows ("input",
"processing", "output"), thin black audio arrows and light red OSC arrows.
"""

import cairo

PAPER = (1.0, 1.0, 243 / 255)
INK = (41 / 255, 47 / 255, 54 / 255)
BLACK = (0, 0, 0)
WHITE = (1, 1, 1)
OSC_LINE = (234 / 255, 107 / 255, 102 / 255)


def rgb(hex_colour):
    hex_colour = hex_colour.lstrip("#")
    return tuple(int(hex_colour[i:i + 2], 16) / 255 for i in (0, 2, 4))


def set_font(ctx, size, bold=False, family="Nimbus Sans"):
    weight = cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL, weight)
    ctx.set_font_size(size)


def draw_text(ctx, x, y, text, size, colour=BLACK, bold=False, align="left", family="Nimbus Sans"):
    """Draws one line of text with its vertical centre on y."""
    set_font(ctx, size, bold, family)
    extents = ctx.text_extents(text)
    if align == "center":
        x -= extents.x_advance / 2
    elif align == "right":
        x -= extents.x_advance
    font_extents = ctx.font_extents()
    baseline = y + (font_extents[0] - font_extents[1]) / 2
    ctx.set_source_rgb(*colour)
    ctx.move_to(x, baseline)
    ctx.show_text(text)


def arrow_head(ctx, x, y, direction, colour, size=6):
    """A filled head whose tip is at (x, y); direction is 'right', 'left', 'down' or 'up'."""
    dx, dy = {"right": (-1, 0), "left": (1, 0), "down": (0, -1), "up": (0, 1)}[direction]
    px, py = -dy, dx
    ctx.set_source_rgb(*colour)
    ctx.move_to(x, y)
    ctx.line_to(x + dx * size + px * size * 0.45, y + dy * size + py * size * 0.45)
    ctx.line_to(x + dx * size - px * size * 0.45, y + dy * size - py * size * 0.45)
    ctx.close_path()
    ctx.fill()


def polyline(ctx, points, colour, width=1.0):
    ctx.set_source_rgb(*colour)
    ctx.set_line_width(width)
    ctx.move_to(*points[0])
    for point in points[1:]:
        ctx.line_to(*point)
    ctx.stroke()


# --- Blocks in the 2022 signal-flow look ------------------------------------
#
# Colours sampled from src/development/pics_development/audio_signalflow.drawio.png.
# One family per part of the system, so a colour means the same thing in every picture.

FAMILY = {
    "input": rgb("#fffc31"),    # input channels, decks, everything on the players' side
    "pa": rgb("#f0a30a"),       # the PA
    "booth": rgb("#fa6800"),    # the booth
    "phones": rgb("#60a917"),   # headphones and other stereo folds
    "speaker": rgb("#00d9c0"),  # speaker management, the Core and its interface
    "osc": rgb("#bf1363"),      # OSC control, remote devices
}
TEXT_ON = {"osc": WHITE}        # black on magenta is hard to read; white keeps the contrast

FONT_FAMILY = "Nimbus Sans"     # the Helvetica draw.io used
FONT_SIZE = 23
ROW_H = 37
FLOW_H = 20
PAD = 10
SEND_DASH = (9, 6)


class Block:
    """A titled box of rows, the way the 2022 drawing builds its buses.

    rows: plain strings are value rows (family colour, left aligned);
    ("sec", text) is a white section row, centred ("input", "processing");
    ("flow",) is a short family-coloured row with a down arrow in it.
    """

    def __init__(self, x, y, w, title, family, rows):
        self.x, self.y, self.w = x, y, w
        self.title = title.split("\n")
        self.family = family
        self.rows = [("val", r) if isinstance(r, str) else r for r in rows]
        self.title_h = ROW_H if len(self.title) == 1 else 12 + 26 * len(self.title)
        self._tops = []
        top = y + self.title_h
        for row in self.rows:
            self._tops.append(top)
            top += FLOW_H if row[0] == "flow" else ROW_H
        self.bottom = top

    @property
    def right(self):
        return self.x + self.w

    def row_mid(self, index):
        h = FLOW_H if self.rows[index][0] == "flow" else ROW_H
        return self._tops[index] + h / 2

    def row_of(self, text):
        for i, row in enumerate(self.rows):
            if len(row) > 1 and row[1] == text:
                return i
        raise KeyError(text)

    def left_port(self, text=None):
        y = self.y + self.title_h / 2 if text is None else self.row_mid(self.row_of(text))
        return (self.x, y)

    def right_port(self, text=None):
        y = self.y + self.title_h / 2 if text is None else self.row_mid(self.row_of(text))
        return (self.right, y)

    @property
    def top_mid(self):
        return (self.x + self.w / 2, self.y)

    @property
    def bottom_mid(self):
        return (self.x + self.w / 2, self.bottom)


def _cell(ctx, x, y, w, h, fill, outline=BLACK):
    ctx.rectangle(x, y, w, h)
    ctx.set_source_rgb(*fill)
    ctx.fill_preserve()
    ctx.set_source_rgb(*outline)
    ctx.set_line_width(1)
    ctx.stroke()


def _fits(ctx, text, width, size, bold):
    set_font(ctx, size, bold, FONT_FAMILY)
    if ctx.text_extents(text).x_advance > width:
        print(f"  too wide for {width:.0f}px: {text!r}")


def draw_block(ctx, block):
    fill = FAMILY[block.family]
    ink = TEXT_ON.get(block.family, BLACK)
    is_osc = block.family == "osc"
    # an OSC block wears a white title with a red rim, as in the 2022 drawing
    title_fill = WHITE if is_osc else fill
    title_ink = BLACK if is_osc else ink
    _cell(ctx, block.x, block.y, block.w, block.title_h, title_fill, OSC_LINE if is_osc else BLACK)
    first = block.y + block.title_h / 2 - 13 * (len(block.title) - 1)
    for i, line in enumerate(block.title):
        _fits(ctx, line, block.w - 2 * PAD, FONT_SIZE, True)
        draw_text(ctx, block.x + block.w / 2, first + 26 * i, line, FONT_SIZE, title_ink,
                  bold=True, align="center", family=FONT_FAMILY)
    for i, row in enumerate(block.rows):
        top = block._tops[i]
        if row[0] == "flow":
            _cell(ctx, block.x, top, block.w, FLOW_H, fill)
            cx = block.x + block.w / 2
            polyline(ctx, [(cx, top + 3), (cx, top + FLOW_H - 3)], BLACK, 1.2)
            arrow_head(ctx, cx, top + FLOW_H - 2, "down", BLACK, 7)
            continue
        if row[0] == "sec":
            _cell(ctx, block.x, top, block.w, ROW_H, WHITE)
            _fits(ctx, row[1], block.w - 2 * PAD, FONT_SIZE, False)
            draw_text(ctx, block.x + block.w / 2, top + ROW_H / 2, row[1], FONT_SIZE, BLACK,
                      align="center", family=FONT_FAMILY)
            continue
        _cell(ctx, block.x, top, block.w, ROW_H, fill)
        _fits(ctx, row[1], block.w - 2 * PAD, FONT_SIZE, False)
        draw_text(ctx, block.x + PAD, top + ROW_H / 2, row[1], FONT_SIZE, ink, family=FONT_FAMILY)


def _direction(a, b):
    if a[0] == b[0]:
        return "down" if b[1] > a[1] else "up"
    return "right" if b[0] > a[0] else "left"


def wire(ctx, points, kind="audio", both_ends=False):
    """An orthogonal line through points; kind is 'audio' (black), 'send' (black, dashed) or 'osc' (red)."""
    colour = OSC_LINE if kind == "osc" else BLACK
    width = 2.0 if kind == "osc" else 1.6
    if kind == "send":
        ctx.set_dash(SEND_DASH)
    polyline(ctx, points, colour, width)
    ctx.set_dash([])
    arrow_head(ctx, *points[-1], _direction(points[-2], points[-1]), colour, 11)
    if both_ends:
        arrow_head(ctx, *points[0], _direction(points[1], points[0]), colour, 11)


def elbow(a, b, mid_x):
    """Right, then up or down at mid_x, then right again: the draw.io orthogonal edge."""
    if abs(a[1] - b[1]) < 0.5:
        return [a, b]
    return [a, (mid_x, a[1]), (mid_x, b[1]), b]


def wire_label(ctx, x, y, text, colour=BLACK, align="left", size=FONT_SIZE - 2):
    draw_text(ctx, x, y, text, size, colour, align=align, family=FONT_FAMILY)


def canvas(path, width, height, scale=1.0):
    """An SVG or PNG surface (by extension) painted with paper; returns (surface, ctx)."""
    if path.endswith(".svg"):
        surface = cairo.SVGSurface(path, width, height)
        surface.restrict_to_version(cairo.SVG_VERSION_1_1)
    else:
        surface = cairo.ImageSurface(cairo.FORMAT_RGB24, int(width * scale), int(height * scale))
    ctx = cairo.Context(surface)
    ctx.scale(scale, scale)
    ctx.set_source_rgb(*PAPER)
    ctx.paint()
    return surface, ctx


SVG_HEADER = ("<!-- SPDX-FileCopyrightText: 2026 Raphael Eismann -->\n"
              "<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->\n"
              "<!-- Generated by tools/diagrams/{script}; edit that, not this file. -->\n")


def finish(surface, path, title="", script=""):
    if path.endswith(".svg"):
        surface.finish()
        with open(path, encoding="utf-8") as f:
            declaration, svg = f.read().split("\n", 1)
        head, rest = svg.split(">", 1)
        svg = f"{head}>\n  <title>{title}</title>{rest}" if title else svg
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"{declaration}\n{SVG_HEADER.format(script=script)}{svg}")
    else:
        surface.write_to_png(path)
    print(path)
