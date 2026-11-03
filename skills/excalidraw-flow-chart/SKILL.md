---
name: excalidraw-flow-chart
description: Use when the user asks for an Excalidraw flow chart, a flow drawn in Obsidian, a diagram of how some code runs step by step (calls, decisions, loops, database writes), or to turn a written or text flow into a drawing. Builds an Obsidian Excalidraw file (.excalidraw.md) from a short Python layout and checks that no line crosses a box.
---

# Excalidraw Flow Chart

Turn a step-by-step flow into an Obsidian Excalidraw drawing. You write a short
Python layout (one line per box), a build script turns it into a
`.excalidraw.md` file, and a checker proves no line runs through a box and no
text spills out of one.

Never hand-place coordinates in the JSON. Write the layout, build, check, look.

## When to use it

- "Draw this flow in Excalidraw" or "make a flow chart in Obsidian".
- "Show how this function runs": calls, decisions, retries, what gets saved.
- "Turn this text flow into a drawing."
- Several related flows that should sit side by side with arrows between them
  (see "Joining several drawings").

Not for free-form sketches, mind maps or architecture boxes with no order.

## The rules

1. **Text.** Box text is centered, size 20. A box whose first line has no
   spaces (a function name like `createUser`) gets that line as a title, size
   28, in the heavy Lilita One font. Excalidraw has no bold; this is the bold.
2. **Lines never go through boxes.** Route around them: `loop_back` runs down
   the left of the column, a join from a side box runs down the right of the
   side column, `down_via` drops below boxes in the way. Always run the
   checker. The drawing is not done until it says `0 problems`.
3. **Database writes.** A "DB (Postgres)" block to the right of the step that
   writes, with one table block per table hanging off it (`main.writes([...])`).
   Each table block: the table name as its title, then what is written.
4. **Colours.** Blue = code step, purple = paid call, green = database, light
   green = a table written, yellow = decision, red = stops. Put this legend at
   the top with `add_legend`.
5. **Decisions** are yellow boxes with labeled arrows ("yes" and "no"). The
   "no" usually goes to a side box; the "yes" carries on down.
6. **Close the drawing's tab in Obsidian before rewriting the file.** If it is
   open, Obsidian saves its old copy over yours.
7. **Plain-text twin.** When asked, keep a plain-text version of the flow next
   to the drawing: box for box, in the same order, with the tables written.
8. **Words in boxes.** Plain English, short lines (about 55 characters at size
   20 in an 820-wide column), no em or en dashes. When a step is not obvious,
   put a concrete example in the box: "Example: 'hunter2' becomes '$2b$12$...'".

## Quick start

Needs Python 3 and nothing else.

1. Copy the `scripts/` folder somewhere next to your work.
2. Write a layout, for example `my_flow.py` (see `examples/signup_flow.py`):

   ```python
   add_legend("signup: one new user signing up", [
       "Colours: blue = code step, purple = paid call, green = database,",
       "light green = a table written, yellow = decision, red = stops.",
   ])
   main = Column(0, 0, 820)
   main.step("handleSignup\nthe form posts an email and a password")
   main.step("Is the email new?", "decision")
   main.side("Stop: show 'that email already has an account'", "stop", label="no")
   main.step("createUser\nsaves the user", label="yes")
   main.writes(["public.user\nemail, password hash, created_at"])
   ```

3. Build and check in one go:

   ```bash
   scripts/build_chart.sh my_flow.py "My Flow.excalidraw.md"
   ```

   It prints `N elements` then `N elements; 0 problems`. It exits with an
   error when the checker finds problems.

4. Look at it before handing it over:

   ```bash
   python3 scripts/render_preview.py "My Flow.excalidraw.md" preview.svg
   qlmanage -t -s 1600 -o . preview.svg   # macOS: writes preview.svg.png
   ```

   The preview is rough (Helvetica, square corners on lines) but shows the
   layout. Quick Look crops wide drawings to a square; shift the SVG's
   `viewBox` to see the right side.

5. Move the file into the vault (tab closed, rule 6) and open it in Obsidian.

The layout file is not run on its own. `build_chart.sh` joins
`helpers.py`, `routes.py`, `column.py`, your layout and `writer.py` into one
script, so every name below is already defined in your layout.

## Layout API

### Column: one top-to-bottom chain of steps

```python
main = Column(x, y, width, side_width=620, side_gap=110)
main = Column(0, 0, 820)                     # the usual
main = Column(0, 0, 820, side_width=740)     # wider side boxes and tables
```

Side boxes, DB blocks and tables sit in a second column at
`main.side_x` (x + width + side_gap), `main.side_width` wide.

| Method | What it does | Example |
|---|---|---|
| `step(text, kind="code", label=None, after=None)` | Adds a box under the last one with an arrow down into it. Returns the box. `label` writes on that arrow; `after` starts the arrow from another box instead of the last one. | `main.step("Paid?", "decision")` |
| `side(text, kind="stop", label=None, box=None, tables=None)` | A box to the right of the last step (or `box`), with a sideways arrow. `tables` hangs a DB block and tables under it. Does not change the chain. | `main.side("Stop: no stock", label="no")` |
| `writes(tables, box=None)` | A "DB (Postgres)" block to the right of the last step, with one table block per item. | `main.writes(["public.order\nstatus = paid"])` |

`kind` is one of `code`, `paid`, `db`, `table`, `decision`, `stop`, `storage`
(teal, for file storage) or `group` (grey).

### Free functions

| Function | What it does | Example |
|---|---|---|
| `add_legend(title, lines)` | Title and lines above the first box. | `add_legend("checkout", ["Colours: ..."])` |
| `loop_back(from_box, to_box, line_x, label=None)` | Out the left of `from_box`, up a line at `line_x`, into the left of `to_box`. Use a more negative `line_x` for an outer loop so loops nest. | `loop_back(left, next_row, -60, label="yes")` |
| `add_route(start_box, end_box, points, label=None, label_at=None, dashed=False, color=...)` | An arrow through exact points (absolute x, y). Every piece must be straight up/down or sideways. | see "Decision that rejoins" |
| `straight_down(start_box, end_box, label=None)` | Bottom centre to top centre; a dog-leg if they are not lined up. | `straight_down(a, b)` |
| `down_via(start_box, end_box, via_y)` | Down to `via_y`, across, down: for skipping past boxes. | `down_via(a, b, a["y"] + 200)` |
| `sideways(start_box, end_box, label=None)` | Side to side at the start box's middle height. | `sideways(step, note)` |
| `add_box(text, x, y, width, kind="code", dashed=False)` | A box placed by hand. | `add_box("note", 900, 0, 400)` |
| `add_text(text, x, y, size=20, color=...)` | Loose text. | `add_text("phase 2", -200, 500)` |
| `add_db(x, y, width)` / `add_tables(db_box, tables)` | The DB block and its tables, placed by hand. | |
| `measure(text)` | Height a box with this text will have. | `measure("a\nb")` |
| `top(box)`, `bottom(box)`, `left(box)`, `right(box)`, `middle_y(box)` | Points on a box, for routes. | `right(core)` |

Boxes are plain dicts: `box["x"]`, `box["y"]`, `box["width"]`, `box["height"]`.

Constants worth knowing: `FONT_SIZE = 20`, `TITLE_SIZE = 28`, `STEP_GAP = 70`
(space between steps), `COLORS` (add your own `kind` here as
`(stroke, fill)`).

## Patterns

### Decision with a side stop

```python
main.step("In stock?", "decision")
main.side("Stop: show 'sold out'\nnothing is charged", "stop", label="no")
main.step("chargeCard\none paid call to the card processor", "paid", label="yes")
```

### Decision whose "no" side box rejoins later

The side box's arrow cannot go straight back left (it would cross the "yes"
steps). Send it out the right of the side box, down past the side column, and
in from above the box where the paths meet:

```python
main.step("Has a coupon?", "decision")
plain = main.side("priceWithoutCoupon\nlist price", "code", label="no")
main.step("applyCoupon\n10% off", label="yes")
total = main.step("Show the total")
route_x = main.side_x + main.side_width + 60
join_y = total["y"] - 35
join_x = total["x"] + total["width"] / 2 + 150
add_route(plain, total, [
    (plain["x"] + plain["width"], middle_y(plain)), (route_x, middle_y(plain)),
    (route_x, join_y), (join_x, join_y), (join_x, total["y"]),
])
```

### Loop back

Keep the box you loop to in a variable, then loop from the decision:

```python
send = main.step("sendWelcomeEmail\npaid email call", "paid")
sent = main.step("Email sent?", "decision")
loop_back(sent, send, -60, label="no: retry,\nup to 3 times")
main.step("Done", label="yes")
```

For a loop inside a loop, give the outer one a line further left
(`-200`) so the two lines never cross.

### Joining several drawings

Build each part as its own drawing first (each must pass the checker), then
write a small JSON file and run `merge_drawings.py`:

```json
{
  "legend": {"title": "checkout: the whole flow",
             "body": "Read left to right. Grey arrows over the top = one part calling the next."},
  "drawings": [
    {"path": "01 signup.excalidraw.md", "title": "1  signup", "subtitle": "a new user signs up", "entry": "handleSignup"},
    {"path": "02 checkout.excalidraw.md", "title": "2  checkout", "subtitle": "paying for a plan", "entry": "startCheckout"}
  ],
  "handoffs": [
    {"from": [0, "createUser", 0], "to": [1, "startCheckout"], "exit": "right"}
  ]
}
```

```bash
python3 scripts/merge_drawings.py merge.json "Whole Flow.excalidraw.md"
python3 scripts/check_drawing.py "Whole Flow.excalidraw.md"
```

- Paths are relative to the JSON file.
- `from` is `[drawing index, box title, which one if that title repeats]`.
- Each drawing's own legend is dropped; the merged one uses `legend`.
- `"exit": "left"` sends the arrow out the left side of the box. Use it when
  the source box has a DB block on its right.
- The heading goes above the `entry` box, so arrows coming down beside it
  never cross it.

## Troubleshooting

The checker prints one line per problem.

| Checker says | What it means | Usual fix |
|---|---|---|
| `LINE THROUGH <box> (arrow from <box>)` | An arrow passes through a box it does not start or end at. | Route around it: `loop_back` with a line further left, `down_via` below the box, or a hand `add_route` down the right of the side column. For a side box that sits in the way of a later `side`, move one of them with `after=` or a separate column. |
| `OVERLAP <a> \| <b>` | Two boxes (or a box and loose text) cover each other. | Usually two `side`/`writes` calls on steps too close together. Add a step between them, or hang the tables off the side box with `side(..., tables=[...])`. For a label, shorten it or move its `label_at`. |
| `TOO WIDE <text> 812 > 796` | A line of text is wider than its box. | Break the line with `\n` (aim for about 55 characters at size 20 in an 820 column), or widen the column. |

Other problems:

- **The drawing shows the old version in Obsidian.** The tab was open while
  you rebuilt. Close the tab, rebuild, reopen.
- **"Switch to EXCALIDRAW VIEW" text shows instead of a drawing.** The
  Excalidraw plugin is not installed or not on; install "Excalidraw" from
  Obsidian's community plugins.
- **Titles are not heavy.** The first line has a space in it. Titles are only
  made from a first line with no spaces.
- **`NameError` when building.** The layout was run on its own. Always build
  through `build_chart.sh`, which joins the helpers in first.
- **Arrow labels sit on a line.** Labels are placed for the common cases.
  Move one by passing `label_at=(x, y)` to `add_route`.

## Files

| File | What it is |
|---|---|
| `scripts/helpers.py` | Box, text and arrow makers, colours, font sizes. |
| `scripts/routes.py` | Arrow routes: `add_route`, `straight_down`, `down_via`, `sideways`, DB block and tables. |
| `scripts/column.py` | `Column`, `loop_back`, `add_legend`, `measure`. |
| `scripts/writer.py` | Writes the Obsidian `.excalidraw.md` file (plain JSON, so it diffs well). |
| `scripts/build_chart.sh` | `build_chart.sh <layout .py> <output .excalidraw.md>`: build, then check. |
| `scripts/check_drawing.py` | The checker. |
| `scripts/render_preview.py` | Rough SVG preview. |
| `scripts/merge_drawings.py` | Joins several drawings with hand-off arrows. |
| `examples/signup_flow.py` | A made-up signup flow using every feature once, and its built drawing. |
