#!/usr/bin/env bash
# Build a .skill file (a ZIP of the skill folder itself) for apps that install
# skills by upload. Leaves out evals/, __pycache__/ and .DS_Store, like the
# release workflows in many skill repos. Reads the skill folder; writes only
# <output-folder>/<skill-name>.skill. Needs bash and zip.
#
# Usage: bash package_skill.sh <skill-folder> [output-folder]
#   output-folder defaults to the current folder.
set -euo pipefail

SKILL_DIR="${1:?usage: package_skill.sh <skill-folder> [output-folder]}"
OUT_DIR="${2:-.}"
command -v zip >/dev/null || { echo "Can't run: zip isn't installed." >&2; exit 2; }
[[ -f "$SKILL_DIR/SKILL.md" ]] || { echo "No SKILL.md in $SKILL_DIR" >&2; exit 1; }

SKILL_DIR="$(cd "$SKILL_DIR" && pwd -P)"
mkdir -p "$OUT_DIR"
OUT_DIR="$(cd "$OUT_DIR" && pwd -P)"
NAME="$(basename "$SKILL_DIR")"
# The name in the frontmatter must match the folder, or agents won't load it.
FM_NAME="$(sed -n '2,/^---$/{s/^name:[[:space:]]*//p}' "$SKILL_DIR/SKILL.md" | head -1 | tr -d "\"'\r")"
if [[ "$FM_NAME" != "$NAME" ]]; then
  echo "The name in SKILL.md ('$FM_NAME') doesn't match the folder ('$NAME')." >&2
  exit 1
fi

OUT="$OUT_DIR/$NAME.skill"
rm -f "$OUT"
(cd "$(dirname "$SKILL_DIR")" && zip -r -X -q "$OUT" "$NAME" \
  -x '*.DS_Store' '*/__pycache__/*' "$NAME/evals/*")
echo "Built $OUT:"
unzip -Z1 "$OUT"
