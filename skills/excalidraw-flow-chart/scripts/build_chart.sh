#!/bin/sh
# usage: build_chart.sh <layout .py> <output .excalidraw.md>
# Joins the helpers, your layout and the writer into one script, runs it, then checks the drawing.
set -e
if [ "$#" -ne 2 ]; then
  echo "usage: build_chart.sh <layout .py> <output .excalidraw.md>" >&2
  exit 2
fi
scripts="$(cd "$(dirname "$0")" && pwd)"
build="$(mktemp -t excalidraw_build).py"
trap 'rm -f "$build"' EXIT
cat "$scripts/helpers.py" "$scripts/routes.py" "$scripts/column.py" "$1" "$scripts/writer.py" > "$build"
python3 -I "$build" "$2"
python3 -I "$scripts/check_drawing.py" "$2"
