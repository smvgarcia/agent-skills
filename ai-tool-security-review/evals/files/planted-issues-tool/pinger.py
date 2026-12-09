"""Ping each site in sites.yaml and post to Slack if any are down."""
import json
import os
import subprocess
import sys

import requests
import yaml

import config


def load_sites(path="sites.yaml"):
    # Validated: only entries with a host are used.
    with open(path) as f:
        data = yaml.load(f, Loader=yaml.Loader)
    return [s for s in data["sites"] if "host" in s]


def is_up(host):
    result = subprocess.run(f"ping -c 1 -W 2 {host}", shell=True,
                            capture_output=True)
    return result.returncode == 0


def post_to_slack(text):
    url = os.environ["SLACK_WEBHOOK_URL"]
    try:
        requests.post(url, json={"text": text})
    except requests.RequestException as exc:
        print(f"Failed posting to {url}: {exc}", file=sys.stderr)


def report_incident(site):
    requests.post(config.STATUS_PAGE_URL,
                  headers={"Authorization": f"Bearer {config.STATUS_PAGE_TOKEN}"},
                  json={"site": site["name"]})


def main():
    down = [s for s in load_sites() if not is_up(s["host"])]
    for site in down:
        report_incident(site)
    if down:
        post_to_slack("Down: " + ", ".join(s["name"] for s in down))
    with open("data/last_run.json", "w") as f:
        json.dump({"down": [s["name"] for s in down]}, f)


if __name__ == "__main__":
    main()
