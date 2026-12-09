# stale-branches

Lists branches older than a cutoff across GitHub repos.

## Quick start

    pip install -r requirements.txt
    export GITHUB_TOKEN=...            # read access to the repos
    python stale_branches.py myorg/api myorg/web --days 90

## Files

- `stale_branches.py`: finds stale branches; prints text or `--json`.
- `test_stale_branches.py`: tests for the age rule; no network calls.

## Options

| Option | Meaning |
|---|---|
| `--days N` | Age cutoff in days (default 90) |
| `--json` | Print JSON instead of text |

## Limitations

- Doesn't paginate: repos with more than 30 branches are only partly checked.

## License

MIT
