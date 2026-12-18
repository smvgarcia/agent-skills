#!/usr/bin/env python3
"""List protected files that a pull request changes without updating their review marker.

A review marker is a hidden line the author puts in a file they've reviewed or
edited, for example:

    <!-- human-review: edited, <name>, YYYY-MM-DD -->

It goes on the first line, or in a SKILL.md, just after the frontmatter (blank
lines in between are fine). A marker anywhere else doesn't count.

Protected files are Markdown files outside the skill folders, every SKILL.md,
every evals/README.md, and any file with a review marker, plus or minus what a
root CURATED_FILES.md lists ("Also protected" and "Not protected" sections).
Test fixtures under a skill's evals/files/ aren't protected by default. The
rules come from skill-authoring-workflow's references/protected-files.md; this
script repeats them so it also works in repos that don't contain that skill.

For each protected file the pull request changes, this prints a line if the
file has no marker, or if its marker didn't change. It prints nothing if there's
nothing to remind about. It's a reminder only: it always exits 0 and changes
nothing.

Run it locally with the pull request's base and head commits:

    python3 .github/scripts/review_marker_reminder.py origin/main HEAD

Needs Python 3.8+ and git.
"""
import fnmatch
import re
import subprocess
import sys

MARKER_RE = re.compile(r"^<!-- human-review: (edited|reviewed), .+, \d{4}-\d{2}-\d{2} -->$")
LIST_ITEM_RE = re.compile(r"^\s*[-*]\s+`([^`]+)`")
LIST_FILE = "CURATED_FILES.md"
COMMENT_TAG = "<!-- review-marker-reminder -->"


def git(*args):
    out = subprocess.run(["git", *args], capture_output=True, text=True)
    return out.stdout if out.returncode == 0 else None


def markers(ref, path):
    """The file's review marker, in a list, if it's where markers go: the
    first non-blank line, or the first non-blank line after the frontmatter.
    A marker anywhere else, such as an example in a docstring, doesn't count."""
    text = git("show", f"{ref}:{path}")
    if text is None:
        return None
    lines = text.splitlines()
    first = lambda start: next((l for l in lines[start:] if l.strip()), None)
    spots = [first(0)]
    if lines and lines[0].strip() == "---":
        end = next((i for i, l in enumerate(lines[1:], 1) if l.strip() == "---"), None)
        if end is not None:
            spots.append(first(end + 1))
    spots = [l for l in spots if l is not None]
    return [l.strip() for l in spots if MARKER_RE.match(l.strip())][:1]


def read_list(head):
    also, notp, section = [], [], None
    text = git("show", f"{head}:{LIST_FILE}") or ""
    for line in text.splitlines():
        if line.startswith("#"):
            h = line.lower()
            section = "not" if "not protected" in h else "also" if "protected" in h else None
            continue
        m = LIST_ITEM_RE.match(line)
        if m and section:
            (notp if section == "not" else also).append(m.group(1))
    return also, notp


def is_protected(path, head_markers, also, notp, skill_dirs):
    if path == LIST_FILE:
        return True
    if any(fnmatch.fnmatch(path, p) for p in notp):
        return False
    if any(fnmatch.fnmatch(path, p) for p in also) or head_markers:
        return True
    if "/evals/files/" in "/" + path:
        return False
    if path.endswith("SKILL.md") or path.endswith("evals/README.md"):
        return True
    in_skill = any(path.startswith(d + "/") for d in skill_dirs)
    return path.endswith(".md") and not in_skill


def main():
    if len(sys.argv) != 3:
        print(__doc__.strip().splitlines()[0], file=sys.stderr)
        print("Usage: review_marker_reminder.py <base-ref> <head-ref>", file=sys.stderr)
        return 0
    base, head = sys.argv[1], sys.argv[2]
    files = (git("ls-tree", "-r", "--name-only", head) or "").splitlines()
    skill_dirs = {f.rsplit("/", 1)[0] for f in files
                  if f.endswith("/SKILL.md") and "/evals/files/" not in "/" + f}
    also, notp = read_list(head)
    changed = git("diff", "--name-status", "--no-renames", f"{base}...{head}")
    if changed is None:
        print(f"Couldn't compare {base} with {head}.", file=sys.stderr)
        return 0

    lines = []
    for row in changed.splitlines():
        status, path = row.split("\t", 1)
        if status.startswith("D"):
            continue
        after = markers(head, path) or []
        if not is_protected(path, after, also, notp, skill_dirs):
            continue
        before = markers(base, path) or []
        if not after:
            lines.append(f"- `{path}` has no review marker.")
        elif after == before:
            lines.append(f"- `{path}` changed, but its review marker didn't (`{after[0]}`).")

    if lines:
        print(COMMENT_TAG)
        print("**Review markers.** These protected files changed in this pull request:\n")
        print("\n".join(lines))
        print("\nIf you reviewed or edited them, update their markers, for example "
              "`<!-- human-review: edited, <name>, YYYY-MM-DD -->`. Keep `edited` if the file "
              "still has your lines. Only the person reviewing sets markers. This is a reminder, "
              "not a failing check.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
