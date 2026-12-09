# Commands for steps 4 and 7

Read this at step 7, and at step 4 if `scripts/quick_scan.sh` can't run. Use the row for the tool's language. Record each command you run and its result for the report.

## Contents

1. Before running anything
2. Tests
3. Dependency audit
4. Checking dependencies exist and are the intended package
5. Secret scanning
6. Running the tool safely
7. When a command can't run

## 1. Before running anything

- Work in a copy or a clone, never in the maintainer's live deployment.
- Use a virtual environment (`python3 -m venv .venv`) or a temporary folder for anything you install.
- Never export the maintainer's real secrets into your environment. A sandbox doesn't limit what a real API key can do.

## 2. Tests

| Language | Command | Notes |
|---|---|---|
| Python | `python -m pip install -r requirements-dev.txt` (or `requirements.txt` plus `pytest`), then `python -m pytest -q` | Look for `pyproject.toml` or `tox.ini` for other setups. |
| Node | `npm ci` (or `npm install` if there's no lock file), then `npm test` | `npm ci` refuses to run without `package-lock.json`. |
| Go | `go test ./...` | |
| Rust | `cargo test` | |
| Ruby | `bundle install`, then `bundle exec rake test` or `bundle exec rspec` | |
| Shell scripts | `bash -n script.sh` for syntax; `shellcheck script.sh` if installable | |

Record: how many passed and failed. If any fail before you change anything, that's the baseline: report it and don't blame later fixes for it.

## 3. Dependency audit

| Language | Command |
|---|---|
| Python | `pip install pip-audit`, then `pip-audit -r requirements.txt` (repeat for each requirements file) |
| Node | `npm audit` (needs `package-lock.json`; otherwise run `npm install --package-lock-only` first) |
| Go | `go install golang.org/x/vuln/cmd/govulncheck@latest`, then `govulncheck ./...` |
| Rust | `cargo install cargo-audit`, then `cargo audit` |
| Ruby | `gem install bundler-audit`, then `bundle-audit check --update` |
| Containers | Name the base image and tag in the report, and suggest the maintainer scan it (`docker scout cves <image>` or `trivy image <image>`) if they use Docker. |

Report "no known vulnerabilities found" when that's the result. It's useful to the maintainer, and it isn't the same as "safe".

## 4. Checking dependencies exist and are the intended package

For each direct dependency:

1. Open its registry page: `https://pypi.org/project/<name>/`, `https://www.npmjs.com/package/<name>`, `https://crates.io/crates/<name>`, `https://pkg.go.dev/<module>`, `https://rubygems.org/gems/<name>`.
2. Check that it exists, links to the project the code expects, and has real history (several releases over time, a repository link).
3. Watch for near-misses of popular names (`reqeusts`, `python-dateutils`) and for names that only exist as a brand-new single release.

Without network access to the registries, list the dependencies in the report and ask the maintainer to check any name they don't recognize.

## 5. Secret scanning

`scripts/quick_scan.sh` does a basic pass over the files and the whole history. For a stronger pass, if installable:

- `gitleaks detect --source <repo> --redact`
- `trufflehog git file://<repo> --only-verified` (the `--only-verified` option contacts providers to test keys; skip it unless the maintainer agrees)

Without the script or a shell, search the files for the secret patterns in `pitfalls.md` section 1, and say history wasn't checked.

Never paste a found secret into the report. Give its type, file and first 4 characters.

## 6. Running the tool safely

Run the tool once only if it can be done without real credentials and without side effects:

- Prefer `--dry-run`, `--help`, or a mode that prints instead of posting.
- Point it at the maintainer's own public data or a small test input.
- Don't post to real chat channels, send email, open issues, or write to real services.
- If it needs a secret to run at all, don't run it. Say so in the report.

## 7. When a command can't run

| Problem | What to do |
|---|---|
| Tool not installed and can't be installed | Say which check didn't run and give the maintainer the command. |
| Network blocked to a registry or service | Same. Name the host that was blocked. |
| API rate limit (GitHub's anonymous limit is 60 requests an hour) | Don't retry in a loop. Say the lookup was rate-limited. |
| Command takes too long | Stop it, try a narrower version (one requirements file, one package), and say what was skipped. |
