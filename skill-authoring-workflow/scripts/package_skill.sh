#!/usr/bin/env bash
# Build a .skill file (a ZIP of the skill folder itself) for apps that install
# skills by upload. Leaves out evals/, __pycache__/ and .DS_Store, like the
# release workflows in many skill repos. Reads the skill folder; writes only
# <output-folder>/<skill-name>.skill. Needs bash and zip.
#
# With --gemini, builds <output-folder>/<skill-name>-gemini.zip instead, to try
# when a Gemini (gemini.google.com) upload fails: SKILL.md at the top of the
# zip rather than inside a folder, as Google's help asks for, with evals/ and
# hidden files (.DS_Store, __MACOSX/, __pycache__/, .pyc) left out. Warns about
# Gemini's limits (100 files, 100 MB in total, a 10 MB SKILL.md) and about
# scripts, which Gemini in Chrome doesn't accept.
#
# Usage: bash package_skill.sh [--gemini] <skill-folder> [output-folder]
#   output-folder defaults to the current folder.
set -euo pipefail

GEMINI=0
if [[ "${1:-}" == "--gemini" ]]; then GEMINI=1; shift; fi
SKILL_DIR="${1:?usage: package_skill.sh [--gemini] <skill-folder> [output-folder]}"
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

if [[ "$GEMINI" == 0 ]]; then
  OUT="$OUT_DIR/$NAME.skill"
  rm -f "$OUT"
  (cd "$(dirname "$SKILL_DIR")" && zip -r -X -q "$OUT" "$NAME" \
    -x '*.DS_Store' '*/__pycache__/*' "$NAME/evals/*")
  echo "Built $OUT:"
  unzip -Z1 "$OUT"
  exit 0
fi

OUT="$OUT_DIR/$NAME-gemini.zip"
rm -f "$OUT"
# Zip the folder's contents, not the folder, so SKILL.md is at the top.
(cd "$SKILL_DIR" && zip -r -X -q "$OUT" . \
  -x '*.DS_Store' '__MACOSX/*' '*/__MACOSX/*' '*__pycache__/*' '*.pyc' 'evals/*')
echo "Built $OUT:"
unzip -Z1 "$OUT"

files=$(unzip -Z1 "$OUT" | grep -vc '/$' || true)
total=$(unzip -l "$OUT" | tail -1 | awk '{print $1}')
skill_md=$(wc -c < "$SKILL_DIR/SKILL.md")
echo "$files files, $total bytes uncompressed."
(( files > 100 )) && echo "WARN: more than 100 files; Gemini's upload will fail."
(( total > 100 * 1024 * 1024 )) && echo "WARN: over 100 MB in total; Gemini's upload will fail."
(( skill_md > 10 * 1024 * 1024 )) && echo "WARN: SKILL.md is over 10 MB; Gemini's upload will fail."
if unzip -Z1 "$OUT" | grep -qE '\.(py|js)$'; then
  echo "NOTE: has .py or .js files. Gemini in Chrome won't accept the skill, and Gemini blocks scripts that need the internet when the skill runs."
fi
exit 0
