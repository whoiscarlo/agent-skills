
STEP_GAP = 70


def measure(text, size=FONT_SIZE):
    lines = text.split("\n")
    is_titled = len(lines) > 1 and " " not in lines[0]
    title_height = TITLE_SIZE * LINE_HEIGHT + TITLE_GAP if is_titled else 0
    body = "\n".join(lines[1:]) if is_titled else text
    return title_height + text_height(body, size) + PADDING * 2


def middle_y(box):
    return box["y"] + box["height"] / 2


def add_legend(title, lines):
    # sits above the first box (y = 0), however many lines it has
    body_y = -40 - len(lines) * FONT_SIZE * LINE_HEIGHT
    add_text(title, 0, body_y - 55, TITLE_SIZE, font=TITLE_FONT)
    add_text("\n".join(lines), 0, body_y, FONT_SIZE, color="#495057")


class Column:
    # one top-to-bottom chain of steps; side boxes, DB blocks and their tables sit to the right
    def __init__(self, x, y, width, side_width=620, side_gap=110):
        self.x = x
        self.width = width
        self.side_x = x + width + side_gap
        self.side_width = side_width
        self.bottom = y
        self.last = None

    def step(self, text, kind="code", label=None, after=None, **arrow):
        source = after if after is not None else self.last
        top_y = self.bottom + (STEP_GAP if source is not None else 0)
        box = add_box(text, self.x, top_y, self.width, kind)
        if source is not None:
            straight_down(source, box, label=label, **arrow)
        self.bottom = box["y"] + box["height"]
        self.last = box
        return box

    def side(self, text, kind="stop", label=None, box=None, tables=None):
        box = box or self.last
        side_y = middle_y(box) - measure(text) / 2
        side_box = add_box(text, self.side_x, side_y, self.side_width, kind)
        sideways(box, side_box, label=label)
        lowest = side_box["y"] + side_box["height"]
        if tables:
            db = add_db(self.side_x, lowest + 50, self.side_width)
            straight_down(side_box, db)
            last_table = add_tables(db, tables)
            lowest = last_table["y"] + last_table["height"]
        self.bottom = max(self.bottom, lowest)
        return side_box

    def writes(self, tables, box=None):
        box = box or self.last
        db = add_db(self.side_x, middle_y(box) - measure("DB (Postgres)") / 2, self.side_width)
        sideways(box, db)
        last_table = add_tables(db, tables)
        self.bottom = max(self.bottom, last_table["y"] + last_table["height"])
        return db


def loop_back(from_box, to_box, line_x, label=None, color="#495057"):
    from_y = middle_y(from_box)
    to_y = middle_y(to_box)
    points = [(from_box["x"], from_y), (line_x, from_y), (line_x, to_y), (to_box["x"], to_y)]
    label_at = None
    if label:
        longest = max(len(line) for line in label.split("\n"))
        label_at = (line_x - longest * FONT_SIZE * CHAR_WIDTH - 14, (from_y + to_y) / 2)
    return add_route(from_box, to_box, points, color=color, label=label, label_at=label_at)
