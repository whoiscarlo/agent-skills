import json, sys
source = open(sys.argv[1]).read()
elements = json.loads(source.split("```json")[1].split("```")[0])["elements"]
by_id = {element["id"]: element for element in elements}
rectangles = [element for element in elements if element["type"] == "rectangle"]
free_texts = [element for element in elements if element["type"] == "text" and not element["containerId"] and not element["groupIds"]]
problems = []
def name(element):
    if element["type"] == "text":
        return element["text"][:35].replace("\n", " ")
    texts = [other for other in elements if other["type"] == "text" and (other.get("containerId") == element["id"] or (element["groupIds"] and other["groupIds"] == element["groupIds"]))]
    return texts[0]["text"][:35].replace("\n", " ") if texts else element["id"]
shapes = rectangles + free_texts
for index, first in enumerate(shapes):
    for second in shapes[index + 1:]:
        if first["x"] < second["x"] + second["width"] and second["x"] < first["x"] + first["width"] and first["y"] < second["y"] + second["height"] and second["y"] < first["y"] + first["height"]:
            problems.append(f"OVERLAP {name(first)} | {name(second)}")
for arrow in [element for element in elements if element["type"] == "arrow"]:
    ends = {arrow["startBinding"]["elementId"], arrow["endBinding"]["elementId"]}
    points = [(arrow["x"] + point[0], arrow["y"] + point[1]) for point in arrow["points"]]
    for (first_x, first_y), (second_x, second_y) in zip(points, points[1:]):
        for shape in rectangles + free_texts:
            if shape["id"] in ends:
                continue
            left, top, right, bottom = shape["x"] + 1, shape["y"] + 1, shape["x"] + shape["width"] - 1, shape["y"] + shape["height"] - 1
            # every segment is straight up/down or sideways
            if first_x == second_x and left < first_x < right and min(first_y, second_y) < bottom and max(first_y, second_y) > top:
                problems.append(f"LINE THROUGH {name(shape)} (arrow from {name(by_id[arrow['startBinding']['elementId']])})")
            if first_y == second_y and top < first_y < bottom and min(first_x, second_x) < right and max(first_x, second_x) > left:
                problems.append(f"LINE THROUGH {name(shape)} (arrow from {name(by_id[arrow['startBinding']['elementId']])})")
for element in elements:
    if element["type"] == "text" and element["containerId"]:
        container = by_id[element["containerId"]]
        longest = max(len(line) for line in element["text"].split("\n")) * element["fontSize"] * 0.56
        if longest > container["width"] - 24:
            problems.append(f"TOO WIDE {name(element)} {int(longest)} > {container['width'] - 24}")
    if element["type"] == "text" and element["groupIds"]:
        longest = max(len(line) for line in element["text"].split("\n")) * element["fontSize"] * 0.56
        if longest > element["width"]:
            problems.append(f"TOO WIDE {name(element)} {int(longest)} > {element['width']}")
print(len(elements), "elements;", len(problems), "problems")
print("\n".join(sorted(set(problems))))
sys.exit(1 if problems else 0)
