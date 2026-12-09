"""Post the stale-branch report to Slack. Meant to run weekly from cron.

Usage:
    notify_slack.py OWNER/REPO [OWNER/REPO ...] [--days N] [--dry-run]

Reads GITHUB_TOKEN and SLACK_WEBHOOK_URL from the environment.

Design notes for maintainers:
- Reuses find_stale() and format_text() from stale_branches.py (one source of truth).
- --dry-run prints the message instead of posting it.
"""

import argparse
import logging
import os
import sys

import requests

from stale_branches import find_stale, format_text

log = logging.getLogger("notify_slack")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("repos", nargs="+")
    parser.add_argument("--days", type=int, default=90)
    parser.add_argument("--dry-run", action="store_true", help="print instead of posting")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, stream=sys.stderr, format="%(message)s")

    token, webhook = os.environ.get("GITHUB_TOKEN"), os.environ.get("SLACK_WEBHOOK_URL")
    if not token or (not webhook and not args.dry_run):
        log.error("GITHUB_TOKEN and SLACK_WEBHOOK_URL must be set")
        return 2
    try:
        rows = [r for repo in args.repos for r in find_stale(repo, args.days, token)]
    except requests.RequestException as exc:
        log.error("GitHub request failed: %s", type(exc).__name__)
        return 2

    text = f"*Stale branches (>{args.days} days)*\n{format_text(rows)}"
    if args.dry_run:
        print(text)
        return 0
    resp = requests.post(webhook, json={"text": text}, timeout=30)
    if not resp.ok:
        log.error("Slack post failed with status %s", resp.status_code)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
