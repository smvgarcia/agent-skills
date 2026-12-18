#!/usr/bin/env python3
"""Check a skill folder against the Agent Skills format and common mistakes.

Read-only: reports problems, changes nothing. Needs Python 3.8+ and PyYAML
(`pip install pyyaml`).

Usage:
    python3 check_skill.py <skill-folder> [--catalog <path-to-catalog-file>]
                           [--protected <repo-folder> --base <git-ref>]

--protected checks the commits between <git-ref> and HEAD in <repo-folder>
against references/protected-files.md: protected files that changed, large
changes to them, commits without an AI-Assisted trailer, and review markers
changed by an AI-assisted commit. It reports WARN lines only.

ERROR lines break the format or the skill's own links, and give exit code 1.
WARN lines are worth a look but may be fine. Exit code 2 means the check
couldn't run (for example, PyYAML is missing).

For the official format check, also run the specification's validator:
    pip install skills-ref && agentskills validate <skill-folder>
"""

import argparse
import json
import os
import fnmatch
import re
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Can't run: PyYAML is missing. Install it with: pip install pyyaml")
    sys.exit(2)

ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PATH_RE = re.compile(r"\b((?:references|scripts|assets)/[A-Za-z0-9_.\-/]+[A-Za-z0-9_])")
TODO_RE = re.compile(r"\bTODO\b")
LIST_ITEM_RE = re.compile(r"^\s*[-*]\s+`([^`]+)`")
MARKER_RE = re.compile(r"^<!-- human-review: (edited|reviewed), .+, \d{4}-\d{2}-\d{2} -->$")
LARGE_CHANGE = 10
TEXT_SUFFIXES = {".md", ".py", ".sh", ".json", ".yaml", ".yml", ".txt", ".js", ".ts"}

errors, warnings = [], []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def read_frontmatter(text):
    if not text.startswith("---\n"):
        err("SKILL.md must start with '---' on the first line (YAML frontmatter).")
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        err("SKILL.md frontmatter has no closing '---' line.")
        return None, text
    raw = text[4:end]
    try:
        data = yaml.safe_load(raw) or {}
    except yaml.YAMLError as exc:
        err(f"Frontmatter isn't valid YAML: {exc}")
        return None, text
    if not isinstance(data, dict):
        err("Frontmatter must be a set of key: value fields.")
        return None, text
    if "<" in raw or ">" in raw.replace(">-", "").replace(">+", ""):
        err("Frontmatter contains '<' or '>'. Angle brackets aren't allowed there.")
    return data, text[end + 5:]


def check_frontmatter(fm, folder):
    extra = set(fm) - ALLOWED_KEYS
    if extra:
        err(f"Frontmatter has fields the format doesn't allow: {', '.join(sorted(extra))}. "
            f"Allowed: {', '.join(sorted(ALLOWED_KEYS))}.")
    name = fm.get("name")
    if not isinstance(name, str) or not name:
        err("Frontmatter needs a 'name'.")
    else:
        if len(name) > 64:
            err(f"'name' is {len(name)} characters; the limit is 64.")
        if not NAME_RE.match(name):
            err(f"'name' ({name}) must be lowercase letters, digits and single hyphens, "
                "not starting or ending with a hyphen.")
        if name != folder.name:
            err(f"'name' ({name}) must match the folder name ({folder.name}).")
        if "claude" in name or "anthropic" in name:
            warn("'name' contains 'claude' or 'anthropic', which Claude apps don't allow.")
    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        err("Frontmatter needs a non-empty 'description'.")
    else:
        if len(desc) > 1024:
            err(f"'description' is {len(desc)} characters; the limit is 1024.")
        if re.search(r"\b(I can|I will|I'll)\b", desc):
            warn("'description' seems to be in the first person; write it in the third person.")
    comp = fm.get("compatibility")
    if comp is not None and (not isinstance(comp, str) or len(comp) > 500):
        err("'compatibility' must be text of 500 characters or fewer.")
    meta = fm.get("metadata")
    if meta is not None:
        if not isinstance(meta, dict):
            err("'metadata' must be a set of key: value fields.")
        else:
            for k, v in meta.items():
                if not isinstance(v, str):
                    err(f"metadata '{k}' must be text (quote it, for example version: \"0.1.0\").")


def check_body(skill_md_text, body, folder):
    lines = skill_md_text.count("\n") + 1
    if lines > 500:
        warn(f"SKILL.md is {lines} lines; the format recommends under 500. Move detail into references/.")
    words = len(body.split())
    if words > 3800:  # roughly 5,000 tokens
        warn(f"SKILL.md body is about {words} words (roughly {int(words * 1.3)} tokens); "
             "the format recommends under about 5,000 tokens.")
    mentioned = set(PATH_RE.findall(skill_md_text))
    for path in sorted(mentioned):
        target = folder / path
        if "<" in path or not target.exists():
            err(f"SKILL.md mentions {path}, which doesn't exist in the skill folder.")
    for sub in ("references", "scripts", "assets"):
        d = folder / sub
        if d.is_dir():
            for f in sorted(d.rglob("*")):
                rel = f.relative_to(folder).as_posix()
                if f.is_file() and rel not in mentioned and not f.name.startswith("."):
                    warn(f"{rel} isn't mentioned in SKILL.md, so agents may never read it.")
    refs = folder / "references"
    if refs.is_dir():
        for f in sorted(refs.glob("*.md")):
            head = f.read_text(encoding="utf-8").splitlines()[:6]
            if not any(re.search(r"\b(Read|Use|Write) (this|it)\b|\bsteps? \d", l) for l in head):
                warn(f"{f.relative_to(folder).as_posix()} doesn't say near the top which step reads it.")


def todo_lines(text):
    """(line number, line) for each TODO outside code blocks and `inline code`.

    Code is skipped so that templates and examples that show a placeholder
    aren't reported; a real placeholder in frontmatter or prose is.
    """
    found, in_fence = [], False
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and TODO_RE.search(re.sub(r"`[^`]*`", "", line)):
            found.append((n, line))
    return found


HIDDEN_RE = re.compile(r"(^|/)(\.DS_Store|__MACOSX|__pycache__|Thumbs\.db)(/|$)|\.pyc$")


def check_files(folder):
    for f in sorted(folder.rglob("*")):
        rel = f.relative_to(folder).as_posix()
        if f.is_file() and HIDDEN_RE.search(rel):
            warn(f"{rel} is a hidden or binary file; remove it before packaging. Gemini's upload can fail on these (conventions.md section 4).")
        if not f.is_file() or f.suffix not in TEXT_SUFFIXES or "__pycache__" in f.parts:
            continue
        rel = f.relative_to(folder).as_posix()
        text = f.read_text(encoding="utf-8", errors="replace")
        if text and not text.endswith("\n"):
            warn(f"{rel} doesn't end with a newline.")
        elif text.endswith("\n\n"):
            warn(f"{rel} ends with blank lines.")
        if any(l != l.rstrip() for l in text.splitlines()):
            warn(f"{rel} has trailing whitespace.")
        if not rel.startswith("evals/files/") and rel != "scripts/check_skill.py":
            for n, line in todo_lines(text):
                warn(f"{rel}:{n} has a TODO: {line.strip()[:90]}")
        if f.parent.name == "scripts" and f.suffix in {".sh", ".py"} and not os.access(f, os.X_OK):
            warn(f"{rel} isn't executable (chmod +x); fine if SKILL.md runs it with bash or python.")


def check_evals(folder, name):
    ev_dir = folder / "evals"
    if not ev_dir.is_dir():
        warn("No evals/ folder.")
        return
    beh = ev_dir / "evals.json"
    if beh.exists():
        try:
            data = json.loads(beh.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            err(f"evals/evals.json isn't valid JSON: {exc}")
            data = None
        if isinstance(data, dict):
            if data.get("skill_name") != name:
                err(f"evals/evals.json skill_name ({data.get('skill_name')}) doesn't match '{name}'.")
            seen_ids, seen_names = set(), set()
            for i, e in enumerate(data.get("evals", []), 1):
                label = e.get("eval_name", f"#{i}")
                for key in ("id", "eval_name", "prompt", "expected_output", "expectations"):
                    if key not in e:
                        err(f"Test {label} is missing '{key}'.")
                if e.get("id") in seen_ids:
                    err(f"Test id {e.get('id')} is used twice.")
                if label in seen_names:
                    err(f"Test name {label} is used twice.")
                seen_ids.add(e.get("id"))
                seen_names.add(label)
                for path in e.get("files", []):
                    if not (folder / path).exists():
                        err(f"Test {label} lists {path}, which doesn't exist.")
                if not e.get("expectations"):
                    err(f"Test {label} has no expectations.")
    else:
        warn("No evals/evals.json (behavior tests).")
    trig = ev_dir / "trigger-evals.json"
    if trig.exists():
        try:
            items = json.loads(trig.read_text(encoding="utf-8"))
            yes = sum(1 for t in items if t.get("should_trigger") is True)
            no = sum(1 for t in items if t.get("should_trigger") is False)
            if yes + no != len(items) or not all(t.get("query") for t in items):
                err("evals/trigger-evals.json: every item needs 'query' and true/false 'should_trigger'.")
            if yes == 0 or no == 0:
                warn("Trigger tests should include both prompts that should and shouldn't load the skill.")
        except (json.JSONDecodeError, AttributeError) as exc:
            err(f"evals/trigger-evals.json isn't a valid list of tests: {exc}")
    else:
        warn("No evals/trigger-evals.json (trigger tests).")
    if not (ev_dir / "README.md").exists():
        warn("No evals/README.md explaining how to run the tests.")


def git(repo, *args):
    out = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip() or f"git {' '.join(args)} failed")
    return out.stdout


def protected_patterns(repo):
    """The repo list's "Also protected" and "Not protected" entries; both empty with no list."""
    also, notp, section = [], [], None
    lst = repo / "CURATED_FILES.md"
    if not lst.exists():
        return None, also, notp
    for line in lst.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            h = line.lower()
            section = "not" if "not protected" in h else "also" if "protected" in h else None
            continue
        m = LIST_ITEM_RE.match(line)
        if m and section:
            (notp if section == "not" else also).append(m.group(1))
    return lst, also, notp


def marker_line(text):
    """The review marker, if it's where markers go: the first non-blank line, or the first non-blank line after the frontmatter."""
    lines = (text or "").splitlines()
    first = lambda start: next((l for l in lines[start:] if l.strip()), None)
    spots = [first(0)]
    if lines and lines[0].strip() == "---":
        end = next((i for i, l in enumerate(lines[1:], 1) if l.strip() == "---"), None)
        if end is not None:
            spots.append(first(end + 1))
    spots = [l for l in spots if l is not None]
    return next((l.strip() for l in spots if MARKER_RE.match(l.strip())), None)


def has_marker(repo, path):
    try:
        text = (repo / path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return False
    return marker_line(text) is not None


def is_protected(path, also, notp, skill_dirs, repo):
    if path == "CURATED_FILES.md":
        return True
    if any(fnmatch.fnmatch(path, pat) for pat in notp):
        return False
    if any(fnmatch.fnmatch(path, pat) for pat in also) or has_marker(repo, path):
        return True
    if "/evals/files/" in "/" + path:
        return False
    if path.endswith("SKILL.md") or path.endswith("evals/README.md"):
        return True
    in_skill = any(path.startswith(d + "/") for d in skill_dirs)
    return path.endswith(".md") and not in_skill


def check_protected(repo, base):
    repo = repo.resolve()
    try:
        files = git(repo, "ls-files").splitlines()
        changed = git(repo, "diff", "--numstat", f"{base}...HEAD").splitlines()
        log = git(repo, "log", "--format=%h%x00%B%x01", f"{base}..HEAD")
    except RuntimeError as e:
        warn(f"--protected couldn't run: {e}")
        return
    skill_dirs = {str(Path(f).parent) for f in files if Path(f).name == "SKILL.md"}
    lst, also, notp = protected_patterns(repo)
    if lst is None:
        warn("No CURATED_FILES.md at the repo root: using the default protected files.")
    for row in changed:
        added, deleted, path = row.split("\t", 2)
        if not is_protected(path, also, notp, skill_dirs, repo) or added == "-":
            continue
        n = max(int(added), int(deleted))
        warn(f"Protected file changed: {path} ({n} line{"" if n == 1 else "s"}). Each change needs an accepted proposal (protected-files.md section 5).")
        if n > LARGE_CHANGE:
            warn(f"{path}: more than {LARGE_CHANGE} lines changed. Stop and explain to the author (protected-files.md section 6).")
        try:
            before = len(git(repo, "show", f"{base}:{path}").splitlines())
        except RuntimeError:
            before = 0
        if before and int(deleted) > before / 2:
            warn(f"{path}: over half of its lines were removed or replaced. Check it wasn't rewritten.")
    for entry in filter(None, (e.strip() for e in log.split("\x01"))):
        sha, msg = entry.split("\x00", 1)
        ai = re.search(r"^AI-Assisted:", msg, re.M) and not re.search(r"^Edited-by:", msg, re.M)
        if not re.search(r"^AI-Assisted:", msg, re.M):
            warn(f"Commit {sha} has no AI-Assisted trailer (protected-files.md section 9). Fine if the author made it.")
        if ai:
            hit = False
            for path in git(repo, "show", "--format=", "--name-only", sha).splitlines():
                if not path or not is_protected(path, also, notp, skill_dirs, repo):
                    continue
                before = after = None
                try:
                    before = marker_line(git(repo, "show", f"{sha}^:{path}"))
                except RuntimeError:
                    pass
                try:
                    after = marker_line(git(repo, "show", f"{sha}:{path}"))
                except RuntimeError:
                    pass
                hit = hit or before != after
            if hit:
                warn(f"Commit {sha} is AI-assisted and changes a review marker. Only the author sets markers (protected-files.md section 10).")


def main():
    p = argparse.ArgumentParser(description="Check a skill folder.")
    p.add_argument("folder", type=Path)
    p.add_argument("--catalog", type=Path, help="catalog or summary file that should list the skill")
    p.add_argument("--protected", type=Path, metavar="REPO", help="repo folder to check for protected-file changes")
    p.add_argument("--base", help="git ref the branch started from, for --protected")
    args = p.parse_args()
    if args.protected and not args.base:
        p.error("--protected needs --base")
    folder = args.folder.resolve()
    skill_md = folder / "SKILL.md"
    if not skill_md.exists():
        print(f"ERROR: no SKILL.md in {folder}")
        return 1
    text = skill_md.read_text(encoding="utf-8")
    fm, body = read_frontmatter(text)
    name = folder.name
    if fm is not None:
        check_frontmatter(fm, folder)
        name = fm.get("name") or name
    check_body(text, body, folder)
    check_files(folder)
    check_evals(folder, name)
    if args.catalog:
        if not args.catalog.exists():
            err(f"Catalog file {args.catalog} doesn't exist.")
        else:
            cat = args.catalog.read_text(encoding="utf-8")
            if name not in cat:
                err(f"Catalog file {args.catalog} doesn't mention {name}.")
            for n, line in todo_lines(cat):
                warn(f"{args.catalog.name}:{n} has a TODO: {line.strip()[:90]}")
    if args.protected:
        check_protected(args.protected, args.base)
    for m in errors:
        print(f"ERROR: {m}")
    for m in warnings:
        print(f"WARN:  {m}")
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s) for {name}.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
