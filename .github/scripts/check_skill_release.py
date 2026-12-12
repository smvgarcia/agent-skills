#!/usr/bin/env python3
"""Check that a release tag and a skill's SKILL.md are ready to release.

Releases in this repo come in two kinds:

- One skill: tagged <skill name>-v<version>, for example efficient-tool-builder-v0.3.0.
  The version in the tag must match the skill's metadata.version.
- Every skill: tagged all-<date>, for example all-2026-12-12 (add .2, .3 and
  so on for a second release on the same day). Each skill keeps its own version.

This script checks the tag and the frontmatter of each skill it covers against
the conventions in CONTRIBUTING.md, and prints the folder name of each skill to
build, one per line, if everything passes.

Run it locally before tagging a release:

    python3 .github/scripts/check_skill_release.py efficient-tool-builder-v0.3.0
    python3 .github/scripts/check_skill_release.py all-2026-12-12

Needs Python 3.8+ and PyYAML (pip install pyyaml). Changes nothing.
Exit codes: 0 ready to release; 1 something needs fixing (each problem is listed).
"""
import datetime
import os
import re
import sys

import yaml

ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
TAG_RE = re.compile(r"^(?P<skill>[a-z0-9]+(?:-[a-z0-9]+)*)-v(?P<version>\d+\.\d+\.\d+)$")
ALL_RE = re.compile(r"^all-(?P<date>\d{4}-\d{2}-\d{2})(?:\.(?P<n>[2-9]|[1-9]\d+))?$")


def check_skill(skill, tag_version=None):
    """Return (problems, fatal_message) for one skill's SKILL.md."""
    problems = []
    skill_md = os.path.join(skill, "SKILL.md")
    if not os.path.isfile(skill_md):
        return [], (f"The tag names the skill '{skill}', but there's no top-level '{skill}/SKILL.md'. "
                    "Check the skill's folder name and the tag.")
    # Accept Windows line endings, in case SKILL.md was saved on Windows.
    text = open(skill_md, encoding="utf-8").read().replace("\r\n", "\n")
    parts = text.split("\n---", 1) if text.startswith("---\n") else None
    if not parts:
        return [], f"{skill_md} doesn't start with frontmatter (a block between two '---' lines)."
    raw = parts[0][4:]
    try:
        fm = yaml.safe_load(raw) or {}
    except yaml.YAMLError as e:
        return [], f"The frontmatter in {skill_md} isn't valid YAML: {e}"

    extra = sorted(set(fm) - ALLOWED_FIELDS)
    if extra:
        problems.append(f"Fields not allowed by the Agent Skills format: {', '.join(extra)}. "
                        f"Only {', '.join(sorted(ALLOWED_FIELDS))} are allowed.")
    if fm.get("name") != skill:
        problems.append(f"The name in SKILL.md ('{fm.get('name')}') doesn't match its folder ('{skill}').")
    if fm.get("license") != "Apache-2.0":
        problems.append(f"license should be Apache-2.0 (found '{fm.get('license')}').")

    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        problems.append("description is missing.")
    else:
        if len(desc) > 1024:
            problems.append(f"description is {len(desc)} characters; the limit is 1,024.")
        if "Trigger terms:" not in desc:
            problems.append("description doesn't end with a 'Trigger terms:' line.")

    meta = fm.get("metadata") or {}
    for key in ("author", "ai-assistance"):
        val = meta.get(key)
        if not isinstance(val, str) or not val.strip():
            problems.append(f"metadata.{key} is missing.")
        elif "TODO" in val:
            problems.append(f"metadata.{key} still has a TODO placeholder.")

    if not re.search(r'^\s+version:\s*"[^"]+"\s*$', raw, re.M):
        problems.append('metadata.version is missing or not in quotes (for example version: "0.1.0").')
    if "updated" in meta and not re.search(r'^\s+updated:\s*"[^"]+"\s*$', raw, re.M):
        problems.append('metadata.updated is optional, but when present it must be in quotes (for example updated: "2026-12-12").')
    version = str(meta.get("version", ""))
    if version and not re.fullmatch(r"\d+\.\d+\.\d+", version):
        problems.append(f"metadata.version is '{version}'; it should look like \"0.9.0\".")
    if tag_version and version and version != tag_version:
        problems.append(f"metadata.version is '{version}', but the tag says '{tag_version}'. "
                        "Bump the version in SKILL.md, or tag the release to match it.")
    updated = str(meta.get("updated", ""))
    if updated:
        try:
            datetime.date.fromisoformat(updated)
        except ValueError:
            problems.append(f"metadata.updated is '{updated}'; it should be a date like \"2026-12-12\".")
    return problems, None


def main():
    if len(sys.argv) != 2:
        print("Usage: check_skill_release.py <tag>, for example efficient-tool-builder-v0.3.0 or all-2026-12-12")
        return 1
    tag = sys.argv[1]

    one = TAG_RE.match(tag)
    every = ALL_RE.match(tag)
    if every:
        try:
            datetime.date.fromisoformat(every.group("date"))
        except ValueError:
            print(f"The tag '{tag}' has an invalid date. Use all-<YYYY-MM-DD>, for example all-2026-12-12.")
            return 1
        skills = sorted(d for d in os.listdir(".") if os.path.isfile(os.path.join(d, "SKILL.md")))
        if not skills:
            print("No skill folders found. Each skill needs a top-level folder with a SKILL.md file.")
            return 1
        versions = [(s, None) for s in skills]
    elif one:
        versions = [(one.group("skill"), one.group("version"))]
    else:
        print(f"The tag '{tag}' doesn't follow either naming scheme: <skill name>-v<version> for one skill "
              "(for example efficient-tool-builder-v0.3.0), or all-<date> for every skill (for example all-2026-12-12). "
              "Create the release again with a tag in one of those forms.")
        return 1

    failed = False
    for skill, tag_version in versions:
        problems, fatal = check_skill(skill, tag_version)
        if fatal:
            print(fatal)
            failed = True
        elif problems:
            print(f"{skill}/SKILL.md isn't ready to release as {tag}:")
            for p in problems:
                print(f"  - {p}")
            failed = True
    if failed:
        return 1
    for skill, _ in versions:
        print(skill)
    return 0


if __name__ == "__main__":
    sys.exit(main())
