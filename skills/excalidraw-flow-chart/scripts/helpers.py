import json
import random
import sys

random.seed(7)
FONT_SIZE = 20
TITLE_SIZE = 28
TITLE_GAP = 6
# Lilita One, Excalidraw's heavy font
TITLE_FONT = 7
LINE_HEIGHT = 1.25
PADDING = 12
CHAR_WIDTH = 0.56

COLORS = {
    "code": ("#1971c2", "#e7f5ff"),
    "paid": ("#9c36b5", "#f3d9fa"),
    "db": ("#2f9e44", "#d3f9d8"),
    "decision": ("#f08c00", "#fff3bf"),
    "stop": ("#e03131", "#ffe3e3"),
    "table": ("#2f9e44", "#f4fce3"),
    "storage": ("#0c8599", "#e3fafc"),
    "group": ("#adb5bd", "#f8f9fa"),
}

elements = []
by_id = {}
text_entries = []


def new_id():
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789"
    return "".join(random.choice(alphabet) for _ in range(8))


def base(kind, x, y, width, height):
    element = {
        "id": new_id(), "type": kind, "x": x, "y": y, "width": width, "height": height, "angle": 0,
        "strokeColor": "#1e1e1e", "backgroundColor": "transparent", "fillStyle": "solid", "strokeWidth": 2,
        "strokeStyle": "solid", "roughness": 0, "opacity": 100, "groupIds": [], "frameId": None,
        "roundness": None, "seed": random.randint(1, 2**31), "version": 1,
        "versionNonce": random.randint(1, 2**31), "isDeleted": False, "boundElements": [],
        "updated": 1793400000000, "link": None, "locked": False,
    }
    elements.append(element)
    by_id[element["id"]] = element
    return element


def text_height(text, size):
    return len(text.split("\n")) * size * LINE_HEIGHT


def add_text(text, x, y, size=FONT_SIZE, color="#1e1e1e", container=None, width=None, align="left", font=2):
    longest = max(len(line) for line in text.split("\n"))
    text_width = width if width else longest * size * CHAR_WIDTH
    element = base("text", x, y, text_width, text_height(text, size))
    element.update({
        "strokeColor": color, "text": text, "originalText": text, "fontSize": size, "fontFamily": font,
        "textAlign": align, "verticalAlign": "middle" if container else "top",
        "containerId": container, "baseline": int(size * 0.9), "lineHeight": LINE_HEIGHT, "autoResize": True,
    })
    text_entries.append(element)
    return element


def add_box(text, x, y, width, kind="code", size=FONT_SIZE, dashed=False):
    stroke, fill = COLORS[kind]
    lines = text.split("\n")
    # a first line with no spaces is a function or file name: drawn as a title in the heavy Lilita One font (Excalidraw has no bold)
    is_titled = len(lines) > 1 and " " not in lines[0]
    title_height = TITLE_SIZE * LINE_HEIGHT + TITLE_GAP if is_titled else 0
    body = "\n".join(lines[1:]) if is_titled else text
    height = title_height + text_height(body, size) + PADDING * 2
    box = base("rectangle", x, y, width, height)
    box.update({"strokeColor": stroke, "backgroundColor": fill, "roundness": {"type": 3}})
    if dashed:
        box["strokeStyle"] = "dashed"
    inner_width = width - PADDING * 2
    if not is_titled:
        label = add_text(text, x + PADDING, y + PADDING, size, container=box["id"], width=inner_width, align="center")
        box["boundElements"].append({"type": "text", "id": label["id"]})
        return box

    group_id = new_id()
    title = add_text(lines[0], x + PADDING, y + PADDING, TITLE_SIZE, width=inner_width, align="center", font=TITLE_FONT)
    body_text = add_text(body, x + PADDING, y + PADDING + title_height, size, width=inner_width, align="center")
    for element in (box, title, body_text):
        element["groupIds"] = [group_id]
    return box


def bottom(box):
    return box["x"] + box["width"] / 2, box["y"] + box["height"]


def top(box):
    return box["x"] + box["width"] / 2, box["y"]


def right(box):
    return box["x"] + box["width"], box["y"] + box["height"] / 2


def left(box):
    return box["x"], box["y"] + box["height"] / 2


def add_arrow(start_box, end_box, start_point, end_point, color="#495057", dashed=False, label=None):
    start_x, start_y = start_point
    end_x, end_y = end_point
    # elbow: go down, across, down, so parallel arrows never cross a box
    if abs(start_x - end_x) > 1 and abs(start_y - end_y) > 1 and start_y < end_y:
        middle_y = start_y + 30
        points = [[0, 0], [0, middle_y - start_y], [end_x - start_x, middle_y - start_y], [end_x - start_x, end_y - start_y]]
    else:
        points = [[0, 0], [end_x - start_x, end_y - start_y]]
    all_x = [point[0] for point in points]
    all_y = [point[1] for point in points]
    arrow = base("arrow", start_x, start_y, max(all_x) - min(all_x), max(all_y) - min(all_y))
    arrow.update({
        "strokeColor": color, "roundness": None, "points": points, "lastCommittedPoint": None,
        "startBinding": {"elementId": start_box["id"], "focus": 0, "gap": 4},
        "endBinding": {"elementId": end_box["id"], "focus": 0, "gap": 4},
        "startArrowhead": None, "endArrowhead": "arrow", "elbowed": False,
    })
    if dashed:
        arrow["strokeStyle"] = "dashed"
    start_box["boundElements"].append({"type": "arrow", "id": arrow["id"]})
    end_box["boundElements"].append({"type": "arrow", "id": arrow["id"]})
    if label:
        is_sideways = abs(start_y - end_y) < 1
        label_x = start_x + points[-2][0] + 8 if len(points) > 2 else (start_x + end_x) / 2 + 8
        label_y = (start_y + end_y) / 2 - 10 if len(points) == 2 else start_y + 40
        if is_sideways:
            # above the arrow, so it never touches the box it points at
            label_x = (start_x + end_x) / 2 - 16
            label_y = start_y - 32
        add_text(label, label_x, label_y, 20, color=color)
    return arrow


def down(start_box, end_box, **options):
    return add_arrow(start_box, end_box, bottom(start_box), top(end_box), **options)


def across(start_box, end_box, **options):
    return add_arrow(start_box, end_box, right(start_box), left(end_box), **options)


