"""List branches older than a cutoff in one or more GitHub repos.

Usage:
    stale_branches.py OWNER/REPO [OWNER/REPO ...] [--days N] [--json]

Reads a token from the GITHUB_TOKEN environment variable.

Design notes for maintainers:
- Results go to stdout and logs go to stderr, so --json output stays parseable.
- Exit codes: 0 no stale branches, 1 stale branches found, 2 error.
- is_stale() holds the age rule, so the tests can check it without calling GitHub.
"""

import argparse
import datetime as dt
import json
import logging
import os
import sys

import requests

API = "https://api.github.com"
log = logging.getLogger("stale_branches")


def is_stale(last, days, now=None):
    """True if a branch whose last commit was at `last` is older than `days`."""
    now = now or dt.datetime.now(dt.timezone.utc)
    cutoff = now - dt.timedelta(days=days - 1)
    return last < cutoff


def find_stale(repo, days, token):
    """Return [{repo, branch, last_commit}] for branches older than `days`."""
    headers = {"Authorization": f"Bearer {token}"}
    stale = []
    resp = requests.get(f"{API}/repos/{repo}/branches", headers=headers, timeout=30)
    resp.raise_for_status()
    for branch in resp.json():
        commit = requests.get(branch["commit"]["url"], headers=headers, timeout=30)
        commit.raise_for_status()
        date_str = commit.json()["commit"]["committer"]["date"]
        last = dt.datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        if is_stale(last, days):
            stale.append({"repo": repo, "branch": branch["name"],
                          "last_commit": last.date().isoformat()})
    return stale


def format_text(rows):
    if not rows:
        return "No stale branches."
    return "\n".join(f"{r['repo']}  {r['branch']}  (last commit {r['last_commit']})"
                     for r in rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("repos", nargs="+", help="repos as OWNER/REPO")
    parser.add_argument("--days", type=int, default=90, help="age cutoff (default 90)")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, stream=sys.stderr, format="%(message)s")

    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        log.error("GITHUB_TOKEN is not set")
        return 2
    try:
        rows = [r for repo in args.repos for r in find_stale(repo, args.days, token)]
    except requests.RequestException as exc:
        log.error("GitHub request failed: %s", type(exc).__name__)
        return 2

    print(json.dumps(rows, indent=2) if args.json else format_text(rows))
    return 1 if rows else 0


if __name__ == "__main__":
    sys.exit(main())
