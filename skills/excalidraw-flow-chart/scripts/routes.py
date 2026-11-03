
def add_route(start_box, end_box, points_absolute, color="#495057", dashed=False, label=None, label_at=None):
    start_x, start_y = points_absolute[0]
    points = [[point_x - start_x, point_y - start_y] for point_x, point_y in points_absolute]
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
        add_text(label, label_at[0], label_at[1], 20, color=color)
    return arrow


def down_via(start_box, end_box, via_y, **options):
    # down to via_y, across, then down: used when other boxes sit between the two
    start_x, start_y = bottom(start_box)
    end_x, end_y = top(end_box)
    return add_route(start_box, end_box, [(start_x, start_y), (start_x, via_y), (end_x, via_y), (end_x, end_y)], **options)


def straight_down(start_box, end_box, label=None, **options):
    start_x, start_y = bottom(start_box)
    end_x, end_y = top(end_box)
    if abs(start_x - end_x) < 1:
        points = [(start_x, start_y), (end_x, end_y)]
    else:
        middle_y = start_y + (end_y - start_y) / 2
        points = [(start_x, start_y), (start_x, middle_y), (end_x, middle_y), (end_x, end_y)]
    # on the last straight piece, below any line running across
    label_y = (start_y + end_y) / 2 - 2 if len(points) == 2 else points[1][1] + 6
    label_at = (end_x + 8, label_y) if label else None
    return add_route(start_box, end_box, points, label=label, label_at=label_at, **options)


def sideways(start_box, end_box, label=None, **options):
    start_x, start_y = right(start_box) if end_box["x"] > start_box["x"] else left(start_box)
    end_x, end_y = left(end_box) if end_box["x"] > start_box["x"] else right(end_box)
    label_at = ((start_x + end_x) / 2 - 16, start_y - 32) if label else None
    return add_route(start_box, end_box, [(start_x, start_y), (end_x, start_y)], label=label, label_at=label_at, **options)


def add_tables(db_box, tables, gap=18):
    # each table hangs off one line down the left of the DB block, like a tree
    spine_x = db_box["x"] + 30
    table_x = db_box["x"] + 70
    table_width = db_box["width"] - 70
    current_y = db_box["y"] + db_box["height"] + gap
    last_table = None
    for table in tables:
        table_box = add_box(table, table_x, current_y, table_width, "table")
        middle_y = table_box["y"] + table_box["height"] / 2
        add_route(db_box, table_box, [(spine_x, db_box["y"] + db_box["height"]), (spine_x, middle_y), (table_x, middle_y)], color="#2f9e44")
        current_y = table_box["y"] + table_box["height"] + gap
        last_table = table_box
    return last_table


def add_db(x, y, width):
    return add_box("DB (Postgres)", x, y, width, "db")


