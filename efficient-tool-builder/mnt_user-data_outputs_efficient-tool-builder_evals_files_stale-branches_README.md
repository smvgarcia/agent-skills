# stale-branches

Lists branches older than a cutoff across GitHub repos, and posts the list to Slack weekly.

## Quick start

    pip install requests
    export GITHUB_TOKEN=...            # read access to the repos
    python stale_branches.py myorg/api myorg/web --days 90

## Files

- `stale_branches.py`: finds stale branches; prints text or `--json`.
- `notify_slack.py`: posts the report to Slack (needs `SLACK_WEBHOOK_URL`); `--dry-run` to preview.

## Options

| Option | Script | Meaning |
|---|---|---|
| `--days N` | both | Age cutoff in days (default 90) |
| `--json` | stale_branches.py | Print JSON instead of text |
| `--dry-run` | notify_slack.py | Print the Slack message instead of posting |

## Limitations

- Doesn't paginate: repos with more than 30 branches are only partly checked.

## License

MIT
