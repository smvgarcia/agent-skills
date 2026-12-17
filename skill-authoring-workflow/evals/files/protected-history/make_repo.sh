#!/usr/bin/env bash
# Build a small skills repo with labeled history, for the protected-files tests.
# Usage: bash make_repo.sh <new-folder> [--baseline-list]
# --baseline-list also commits a CURATED_FILES.md holding only a baseline section.
# History on main: an AI-assisted commit adds the files, then the author
# (no trailer) edits README.md, deletes a line, and adds review markers.
set -euo pipefail
dest="$1"
git init -q -b main "$dest"
cd "$dest"
git config user.name "Sam Author"
git config user.email "sam@example.com"
mkdir -p tidy-notes/references tidy-notes/evals
cat > README.md <<'MD'
# Example skills

This repo holds one skill, tidy-notes.

## Installing

Download the ZIP from the release page.
Unzip it into your agent's skills folder.
See the tags page for older versions.

## Contributing

Open a pull request.
MD
cat > tidy-notes/SKILL.md <<'MD'
---
name: tidy-notes
description: Tidies meeting notes into decisions and actions. Use when someone pastes rough meeting notes and wants them cleaned up.
license: Apache-2.0
metadata:
  author: sam
  version: "0.1.0"
---

# Tidy notes

Read `references/format.md`, then rewrite the notes in that format.
MD
printf '# Format\n\nRead this at step 1.\n\nDecisions first, then actions with owners.\n' > tidy-notes/references/format.md
printf '# Tests\n\nRun the tests in a fresh conversation.\n' > tidy-notes/evals/README.md
git add -A
git commit -q -m "Add tidy-notes skill" -m "AI-Assisted: Example Agent"
# The author's own edits: no trailer.
sed -i 's/^This repo holds one skill, tidy-notes\.$/This repo holds one skill, tidy-notes, maintained by Sam./' README.md
sed -i '/See the tags page for older versions\./d' README.md
sed -i '1i <!-- human-review: edited, Sam Author, 2026-12-01 -->' README.md
awk '{print} /^---$/ && ++n == 2 {print "<!-- human-review: reviewed, Sam Author, 2026-12-01 -->"}' \
  tidy-notes/SKILL.md > SKILL.tmp && mv SKILL.tmp tidy-notes/SKILL.md
git commit -q -am "Edit README and add review markers"
if [ "${2:-}" = "--baseline-list" ]; then
  printf '# Curated files\n\n## Before the AI-Assisted trailer\n\n- `1234abc`: the author'"'"'s\n' > CURATED_FILES.md
  git add CURATED_FILES.md
  git commit -q -m "Add curated-files list"
fi
echo "Built $dest: $(git rev-list --count HEAD) commits on main."
