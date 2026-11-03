import html
import json
import sys

# usage: render_preview.py <drawing .excalidraw.md> <out .svg>: a rough preview to look at, not the real Excalidraw look


def attr(value):
    # drawings can come from anyone: escape every value written into an SVG attribute
    return html.escape(str(value), quote=True)


source = open(sys.argv[1]).read()
elements = json.loads(source.split("```json")[1].split("```")[0])["elements"]
for element in elements:
    # numbers only, so nothing but a number reaches the SVG
    for key in ("x", "y", "width", "height"):
        element[key] = float(element[key])
    element["points"] = [[float(point[0]), float(point[1])] for point in element.get("points", [])]
all_x = [element["x"] for element in elements] + [element["x"] + element["width"] for element in elements]
all_y = [element["y"] for element in elements] + [element["y"] + element["height"] for element in elements]
min_x, min_y = min(all_x) - 40, min(all_y) - 40
width, height = max(all_x) - min_x + 40, max(all_y) - min_y + 40
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{min_x} {min_y} {width} {height}" width="{width}" height="{height}">',
         f'<rect x="{min_x}" y="{min_y}" width="{width}" height="{height}" fill="white"/>']
for element in elements:
    if element["type"] == "rectangle":
        dash = ' stroke-dasharray="8 6"' if element["strokeStyle"] == "dashed" else ""
        parts.append(f'<rect x="{float(element["x"])}" y="{float(element["y"])}" width="{float(element["width"])}" height="{float(element["height"])}" rx="12" '
                     f'fill="{attr(element["backgroundColor"])}" stroke="{attr(element["strokeColor"])}" stroke-width="2"{dash}/>')
for element in elements:
    if element["type"] == "arrow":
        points = "M " + " L ".join(f'{element["x"] + point[0]} {element["y"] + point[1]}' for point in element["points"])
        dash = ' stroke-dasharray="8 6"' if element["strokeStyle"] == "dashed" else ""
        last_x, last_y = element["x"] + element["points"][-1][0], element["y"] + element["points"][-1][1]
        absolute = [(element["x"] + point[0], element["y"] + point[1]) for point in element["points"]]
        for (first_x, first_y), (second_x, second_y) in zip(absolute, absolute[1:]):
            parts.append(f'<line x1="{first_x}" y1="{first_y}" x2="{second_x}" y2="{second_y}" stroke="{attr(element["strokeColor"])}" stroke-width="3"{dash}/>')
        parts.append(f'<circle cx="{last_x}" cy="{last_y}" r="5" fill="{attr(element["strokeColor"])}"/>')
for element in elements:
    if element["type"] != "text":
        continue
    size = element["fontSize"]
    weight = "bold" if element["fontFamily"] == 7 else "normal"
    lines = element["text"].split("\n")
    total_height = len(lines) * size * 1.25
    top = element["y"] + (element["height"] - total_height) / 2 if element["containerId"] else element["y"]
    anchor, text_x = ("middle", element["x"] + element["width"] / 2) if element["textAlign"] == "center" else ("start", element["x"])
    for index, line in enumerate(lines):
        line_y = top + size * 1.25 * index + size
        parts.append(f'<text x="{text_x}" y="{line_y}" font-family="Helvetica" font-size="{float(size)}" font-weight="{weight}" '
                     f'text-anchor="{anchor}" fill="{attr(element["strokeColor"])}">{html.escape(line)}</text>')
parts.append("</svg>")
open(sys.argv[2], "w").write("\n".join(parts))
