# SPDX-FileCopyrightText: 2026 Raphael Eismann
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Restyles a draw.io file in place to the look of the 2022 signal flow (see diagram_style.py).

Only style attributes change: fill, outline, font, line colour, orthogonal edges.
Cells, values, geometry and connections stay as they are. The diagram is written
back uncompressed, so later diffs are readable; draw.io opens both forms.

Usage, from the repository root:
  python3 tools/diagrams/restyle_drawio.py <file.drawio> <cell-id>=<family> ...
A cell named with a family gets its fill; every edge touching an 'osc' cell turns red,
as do labels whose text is OSC.
"""

import base64
import re
import sys
import urllib.parse
import zlib
from html import unescape

FILL = {"input": "#FFFC31", "pa": "#F0A30A", "booth": "#FA6800", "phones": "#60A917",
        "speaker": "#00D9C0", "osc": "#BF1363"}
TEXT_ON = {"osc": "#FFFFFF"}
PAPER = "#FFFFF3"
OSC_LINE = "#EA6B66"


def decode(diagram_body):
    body = diagram_body.strip()
    if body.startswith("<"):
        return body
    return urllib.parse.unquote(zlib.decompress(base64.b64decode(body), -15).decode())


def set_style(cell, **values):
    style = re.search(r'style="([^"]*)"', cell).group(1)
    parts = [p for p in style.split(";") if p and p.split("=")[0] not in values]
    parts += [f"{k}={v}" for k, v in values.items()]
    return cell.replace(f'style="{style}"', 'style="' + ";".join(parts) + ';"', 1)


def restyle_cell(cell, families, osc_ids):
    cell_id = re.search(r'id="([^"]*)"', cell).group(1)
    if 'style="' not in cell:
        return cell
    if 'edge="1"' in cell:
        ends = set(re.findall(r'(?:source|target)="([^"]*)"', cell))
        colour = OSC_LINE if ends & osc_ids else "#000000"
        return set_style(cell, edgeStyle="orthogonalEdgeStyle", rounded="0", strokeColor=colour,
                         strokeWidth="2" if colour == OSC_LINE else "1")
    if "shape=image" in cell:
        return cell
    value = unescape(re.sub(r"<[^>]+>", "", unescape(re.search(r'value="([^"]*)"', cell).group(1))))
    if "text;" in cell:
        colour = OSC_LINE if value.strip() == "OSC" else "#000000"
        return set_style(cell, fontColor=colour, fontFamily="Helvetica", fontSize="16")
    family = families.get(cell_id)
    if family is None:
        return set_style(cell, fontFamily="Helvetica", fontSize="16", strokeColor="#000000")
    return set_style(cell, fillColor=FILL[family], strokeColor="#000000", shadow="0", gradientColor="none",
                     fontColor=TEXT_ON.get(family, "#000000"), fontFamily="Helvetica", fontSize="16",
                     fontStyle="1")


def restyle(path, families):
    text = open(path, encoding="utf-8").read()
    match = re.search(r"(<diagram[^>]*>)(.*?)(</diagram>)", text, re.S)
    model = decode(match.group(2))
    osc_ids = {cell_id for cell_id, family in families.items() if family == "osc"}
    model = re.sub(r"<mxCell [^>]*>", lambda m: restyle_cell(m.group(0), families, osc_ids), model)
    model = re.sub(r'<mxGraphModel ([^>]*?)(?: background="[^"]*")?>',
                   lambda m: f'<mxGraphModel {m.group(1)} background="{PAPER}">', model, count=1)
    text = text[:match.start(2)] + model + text[match.end(2):]
    text = re.sub(r'<mxfile ([^>]*?) compressed="[^"]*"', r"<mxfile \1", text)
    text = text.replace("<mxfile ", '<mxfile compressed="false" ', 1)
    open(path, "w", encoding="utf-8").write(text)
    print(path)


if __name__ == "__main__":
    restyle(sys.argv[1], dict(arg.split("=", 1) for arg in sys.argv[2:]))
