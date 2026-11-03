import copy
import json
import os
import random
import sys

# usage: merge_drawings.py <merge .json> <out .excalidraw.md>
# Places several drawings side by side, gives each a heading, and draws the hand-off arrows over the top.
#
# merge .json (drawing paths are relative to the .json file):
# {
#   "legend": {"title": "checkout: the whole flow", "body": "Read left to right. Grey arrows over the top = one part calling the next."},
#   "drawings": [
#     {"path": "01 signup.excalidraw.md", "title": "1  signup", "subtitle": "a new user signs up", "entry": "handleSignup"},
#     {"path": "02 checkout.excalidraw.md", "title": "2  checkout", "subtitle": "paying for a plan", "entry": "startCheckout"}
#   ],
#   "handoffs": [
#     {"from": [0, "createUser", 0], "to": [1, "startCheckout"], "exit": "right"}
#   ]
# }
# "from" is [drawing index, box title, which one if the title repeats (0 = highest)].
# "exit" is "right" (default) or "left": use "left" when the source box has a DB block on its right.
random.seed(11)
GAP = 900
LANE_STEP = 34
CHAR_WIDTH = 0.56
TITLE_FONT = 7


def new_id():
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789"
    return "".join(random.choice(alphabet) for _ in range(8))


def load(path):
    source = open(path).read()
    return json.loads(source.split("```json")[1].split("```")[0])["elements"]


def is_legend(element):
    return element["type"] == "text" and not element["containerId"] and not element["groupIds"] and element["y"] < -60


def renamed(elements):
    # every drawing was made from the same random seed, so ids repeat across them
    ids = {element["id"]: new_id() for element in elements}
    groups = {}
    result = []
    for element in elements:
        element = copy.deepcopy(element)
        element["id"] = ids[element["id"]]
        element["groupIds"] = [groups.setdefault(group, new_id()) for group in element["groupIds"]]
        if element.get("containerId"):
            element["containerId"] = ids[element["containerId"]]
        element["boundElements"] = [{**bound, "id": ids[bound["id"]]} for bound in element["boundElements"] if bound["id"] in ids]
        for binding in ("startBinding", "endBinding"):
            if element.get(binding):
                element[binding] = {**element[binding], "elementId": ids[element[binding]["elementId"]]}
        result.append(element)
    return result


def bounds(elements):
    lefts, rights = [], []
    for element in elements:
        if element["type"] == "arrow":
            points_x = [element["x"] + point[0] for point in element["points"]]
            lefts.append(min(points_x))
            rights.append(max(points_x))
        else:
            lefts.append(element["x"])
            rights.append(element["x"] + element["width"])
    return min(lefts), max(rights)


def find_box(elements, title, occurrence=0):
    found = []
    for text in elements:
        if text["type"] != "text" or text["text"].split("\n")[0] != title:
            continue
        for box in elements:
            if box["type"] != "rectangle":
                continue
            if box["id"] == text.get("containerId") or (text["groupIds"] and box["groupIds"] == text["groupIds"]):
                found.append(box)
    found.sort(key=lambda box: box["y"])
    if len(found) <= occurrence:
        sys.exit(f"no box titled {title!r} (number {occurrence}) in that drawing")
    return found[occurrence]


def base(kind, x, y, width, height):
    return {
        "id": new_id(), "type": kind, "x": x, "y": y, "width": width, "height": height, "angle": 0,
        "strokeColor": "#1e1e1e", "backgroundColor": "transparent", "fillStyle": "solid", "strokeWidth": 2,
        "strokeStyle": "solid", "roughness": 0, "opacity": 100, "groupIds": [], "frameId": None,
        "roundness": None, "seed": random.randint(1, 2**31), "version": 1,
        "versionNonce": random.randint(1, 2**31), "isDeleted": False, "boundElements": [],
        "updated": 1793400000000, "link": None, "locked": False,
    }


def text(content, x, y, size, color="#1e1e1e", font=2):
    longest = max(len(line) for line in content.split("\n"))
    element = base("text", x, y, longest * size * CHAR_WIDTH, len(content.split("\n")) * size * 1.25)
    element.update({
        "strokeColor": color, "text": content, "originalText": content, "fontSize": size, "fontFamily": font,
        "textAlign": "left", "verticalAlign": "top", "containerId": None, "baseline": int(size * 0.9),
        "lineHeight": 1.25, "autoResize": True,
    })
    return element


def route(start_box, end_box, points_absolute):
    start_x, start_y = points_absolute[0]
    points = [[point_x - start_x, point_y - start_y] for point_x, point_y in points_absolute]
    points_x = [point[0] for point in points]
    points_y = [point[1] for point in points]
    arrow = base("arrow", start_x, start_y, max(points_x) - min(points_x), max(points_y) - min(points_y))
    arrow.update({
        "strokeColor": "#868e96", "strokeWidth": 3, "points": points, "lastCommittedPoint": None,
        "startBinding": {"elementId": start_box["id"], "focus": 0, "gap": 4},
        "endBinding": {"elementId": end_box["id"], "focus": 0, "gap": 4},
        "startArrowhead": None, "endArrowhead": "arrow", "elbowed": False,
    })
    start_box["boundElements"].append({"type": "arrow", "id": arrow["id"]})
    end_box["boundElements"].append({"type": "arrow", "id": arrow["id"]})
    return arrow


if len(sys.argv) != 3:
    sys.exit("usage: merge_drawings.py <merge .json> <out .excalidraw.md>")
config_dir = os.path.dirname(os.path.abspath(sys.argv[1]))
config = json.load(open(sys.argv[1]))
parts = config["drawings"]
handoffs = config.get("handoffs", [])

drawings = [renamed([element for element in load(os.path.join(config_dir, part["path"])) if not is_legend(element)]) for part in parts]
spans = []
next_left = 0
for elements in drawings:
    left, right = bounds(elements)
    shift = next_left - left
    for element in elements:
        element["x"] += shift
    spans.append((next_left, next_left + right - left))
    next_left += right - left + GAP

merged = [element for elements in drawings for element in elements]
heading_y = -260
lane_top = heading_y - 120

# a heading sits at its part's entry box, so the arrow coming down beside that box never crosses it
for index, part in enumerate(parts):
    heading_x = find_box(drawings[index], part["entry"])["x"] if part.get("entry") else spans[index][0]
    merged.append(text(part["title"], heading_x, heading_y, 28, font=TITLE_FONT))
    if part.get("subtitle"):
        merged.append(text(part["subtitle"], heading_x, heading_y + 48, 20, color="#495057"))

if config.get("legend"):
    legend_y = lane_top - 60 - len(handoffs) * LANE_STEP - 160
    merged.append(text(config["legend"]["title"], spans[0][0], legend_y, 28, font=TITLE_FONT))
    merged.append(text(config["legend"]["body"], spans[0][0], legend_y + 50, 20, color="#495057"))

arrivals = {}
for number, handoff in enumerate(handoffs):
    from_index, from_title, occurrence = (handoff["from"] + [0])[:3]
    to_index, to_title = handoff["to"]
    source = find_box(drawings[from_index], from_title, occurrence)
    target = find_box(drawings[to_index], to_title)
    arrival = arrivals.get(to_index, 0)
    arrivals[to_index] = arrival + 1
    # out of the source's side, up a lane in the gap beside its part, over the top, down beside the target
    middle = source["y"] + source["height"] / 2
    if handoff.get("exit") == "left":
        exit_side_x = source["x"]
        exit_x = spans[from_index][0] - 80 - number * LANE_STEP
    else:
        exit_side_x = source["x"] + source["width"]
        exit_x = spans[from_index][1] + 80 + number * LANE_STEP
    top_y = lane_top - number * LANE_STEP
    down_x = target["x"] - 50 - arrival * LANE_STEP
    arrive_y = target["y"] + 18 + arrival * 12
    points = [(exit_side_x, middle), (exit_x, middle), (exit_x, top_y), (down_x, top_y),
              (down_x, arrive_y), (target["x"], arrive_y)]
    merged.append(route(source, target, points))

drawing = {
    "type": "excalidraw", "version": 2, "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
    "elements": merged, "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff"}, "files": {},
}
texts = [element for element in merged if element["type"] == "text"]
text_section = "\n\n".join(f"{element['text']} ^{element['id']}" for element in texts)
document = (
    "---\n\nexcalidraw-plugin: parsed\ntags: [excalidraw]\n\n---\n"
    "==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==\n\n\n"
    "# Excalidraw Data\n\n## Text Elements\n" + text_section + "\n\n%%\n## Drawing\n```json\n"
    + json.dumps(drawing, indent=1, ensure_ascii=False) + "\n```\n%%"
)
open(sys.argv[2], "w").write(document)
print(len(merged), "elements")
