# Pitfalls checklist

Read this at step 5. Go through every section that applies to the tool. Sections are ordered from riskiest to least risky.

For each lead from step 4 and each item below, read the code in context and decide: **finding** (a real issue for this tool) or **discard**. Judge against the threat model from step 3. The same pattern is **Low** when the tool only sees the maintainer's own data, and **Fix now** when strangers control the input.

## Contents

1. Secrets
2. Running or interpreting untrusted input
3. Dependencies
4. Unattended runs
5. CI workflows
6. Files, archives and paths
7. Network calls
8. Web apps and anything others can reach
9. Tools that call an LLM
10. Output that lands somewhere else
11. Containers and deployment files
12. Resource limits
13. Claims in docs, comments and tests
14. Personal information

## 1. Secrets
- Real keys, tokens, passwords, webhook URLs or database URLs in code, config, notebooks, examples, tests, or anywhere in git history. Deleting a secret in a later commit doesn't remove it from history. Placeholders (`your-key-here`, `T000/B000/SECRET`) are fine: say so rather than flagging them.
- `.env` or key files committed now or in the past, or missing from `.gitignore`.
- Secrets leaking at runtime: printed in logs, included in error text (HTTP libraries often put the full URL in their errors), sent to chat, written to state files, shown in a web page.
- Secrets in browser or mobile code. Anything sent to a browser is public.
- Secrets passed as command-line arguments or written into crontabs.
- Secret files without restrictive permissions (recommend `chmod 600`), or docs that don't say to set them.

## 2. Running or interpreting untrusted input
- `eval`, `exec`, `new Function`, `compile` on anything not hardcoded.
- Shell commands built from strings: Python `shell=True`, `os.system`, `os.popen`; Node `child_process.exec`; shell scripts with unquoted `$var`, `eval`, or `source` of a file someone else can write.
- Unsafe deserialization: `pickle`, `marshal`, `shelve`, `yaml.load` without a safe loader (`yaml.safe_load` and `yaml.SafeLoader` are fine), `jsonpickle`, `torch.load` on untrusted files.
- SQL built with string formatting instead of parameters.
- User input rendered as a template (Jinja2 and similar).
- Regular expressions built from user input.
- Dynamic imports or plugins loaded from a path that input controls.

## 3. Dependencies
- Package names that don't exist on the registry, or aren't the intended project. AI tools sometimes invent plausible names, and attackers register them ("slopsquatting"). Check each dependency on its registry page. Also watch for misspellings of popular packages.
- Unpinned versions (`>=`, `^`, `~`, `*`, `latest`). Fine for tools run by hand; Fix soon for anything unattended.
- Known vulnerabilities (step 7 runs the audit).
- Install steps that run remote code: `curl … | bash`, `pip install git+https://…@main`, npm `postinstall` scripts.
- Container images referenced by tag rather than digest, for unattended jobs.

## 4. Unattended runs
- Auto-update before each run (`git pull`, `pip install -U`, pulling `:latest`).
- Cron jobs, scheduled tasks and Kubernetes CronJobs: which user they run as, what they can write, where their secrets live.
- Failures that look like success (a broken job that posts nothing looks like a quiet week).
- Bots or webhooks that act on incoming messages.

## 5. CI workflows (GitHub Actions and similar)
- `pull_request_target` or `workflow_run` triggers that check out or run pull request code: outsiders can run code with the repo's secrets. Usually Fix now.
- `${{ github.event.* }}` values (titles, branch names, comment bodies) inside `run:` scripts. Pass them through `env:` instead.
- No `permissions:` block, or more permissions than needed.
- Actions referenced by tag or branch (`@v4`, `@main`) instead of a full commit SHA.
- Secrets echoed to logs or passed to steps that don't need them.

## 6. Files, archives and paths
- Archive extraction without path checks: `extractall`, `unzip`, `tar -x` on downloaded archives (`../` paths can overwrite files elsewhere). Reading members without extracting is safest.
- File paths built from input without checking they stay inside the intended folder.
- World-writable permissions (`chmod 777`), predictable `/tmp` paths.
- Important state files written in place, where a crash would corrupt them.

## 7. Network calls
- Hosts or URLs chosen by input: the tool can be pointed at internal services or cloud metadata addresses (`169.254.169.254`). Check what is validated and whether the host is fixed.
- Certificate checks turned off: `verify=False`, `rejectUnauthorized: false`, `curl -k`.
- Plain `http://` for anything carrying secrets or code.
- No timeouts (Python `requests` has none by default), so a hung server hangs the tool.

## 8. Web apps and anything others can reach

*Skip if the tool is only run locally.*
- No authentication, or authentication checked only in the browser.
- Users able to see or change other users' data by changing an ID.
- Debug mode on (`debug=True`, `DEBUG = True`), stack traces shown to users.
- Listening on `0.0.0.0` when only local access is intended.
- User content inserted as HTML (`innerHTML`, `dangerouslySetInnerHTML`, `|safe`).
- No CSRF protection on forms that change things; CORS `*` with credentials.
- Default or hardcoded admin passwords, session secrets or signing keys.
- Uploads without type and size limits; no rate limits on login.

## 9. Tools that call an LLM
- API keys in browser code.
- Prompt injection: untrusted content (web pages, emails, documents, issue text) given to a model that can then act (send messages, run tools, write files). Limit what the model can do with untrusted input, and require a person to confirm consequential actions.
- Model output used as code, shell commands, SQL or HTML without checks.
- No spending limit on the API key.

## 10. Output that lands somewhere else
- Chat messages: mentions (`<!channel>`, `@everyone`), links and formatting from untrusted text. Slack needs `&`, `<`, `>` escaped.
- Markdown or HTML: links, images, raw HTML, and tables broken by `|` or line breaks.
- CSV and spreadsheets: cells starting with `=`, `+`, `-`, `@` run as formulas.
- Logs: line breaks in input can fake log lines.

## 11. Containers and deployment files
- Running as root, `privileged: true`, host mounts (`hostPath`, `docker.sock`).
- Writable root filesystem where read-only would work; service account tokens mounted when unused.
- Secrets written into manifests or image layers; a Dockerfile that copies `.env` or `.git`.
- No memory limits or job deadlines.

## 12. Resource limits

*Usually Fix soon or Low: the harm is an outage, not a break-in.*
- Unbounded downloads or reads from sources that aren't fully trusted. For compressed input, also cap the unpacked size and number of entries.
- Timeouts per read rather than in total (a slow trickle keeps the tool waiting).
- XML parsing without `defusedxml`; unbounded retries or concurrency.

## 13. Claims in docs, comments and tests
- Comments or docs that promise a safety property ("never logs the token", "validated", "read-only"). Find the code that does it and confirm it holds on every path, including errors. AI-written code often states these confidently; treat each as a lead.
- Tests that look like security tests but don't exercise the dangerous case.
- Setup docs that tell users to weaken security (`chmod 777`, turning off certificate checks, pasting keys into files that get committed).

Confirmed claims go in the report as strengths. Broken claims are findings.

## 14. Personal information
- Personal or work emails in commit metadata. Not a vulnerability: mention once as a privacy choice.
- Real names, internal URLs, hostnames or customer data in examples, tests or screenshots.

## Fixes that usually apply

Use these when writing the fix for a finding. Adapt them to the language and the existing code style.

| Finding | Usual fix |
|---|---|
| Real secret in code or history | Revoke it at the issuing service, create a new one, read it from an environment variable or secret store. Removing it from history is optional afterward. |
| Secret in logs or errors | Log only the exception type or a fixed message. In Python, raise a new error `from None` so the original (with the URL) isn't chained. |
| Shell command from input | Pass a list of arguments with no shell (`subprocess.run(["ping", "-c", "1", host])`), and validate the value (for a hostname, allow only letters, digits, dots and hyphens). |
| Unsafe YAML or pickle | `yaml.safe_load`. Replace pickle with JSON for anything not created by the tool itself. |
| String-built SQL | Parameterised queries (`cur.execute("... WHERE id = ?", (x,))`). |
| `pull_request_target` running PR code | Use `pull_request` instead. If secrets are truly needed, split into a workflow that runs untrusted code without secrets and one that doesn't run untrusted code. |
| Untrusted values in `run:` | Move them to `env:` and reference `"$VAR"` in the script. |
| No `permissions:` | Add `permissions: contents: read` at the top level, and grant more only to jobs that need it. |
| Unpinned actions | Pin to the full commit SHA with the version in a comment; Dependabot keeps them current. |
| Unpinned packages in unattended jobs | A lock file with hashes (see `fix-delivery.md`). |
| Auto-update before each run | Make updates a manual step, or off by default with a clear warning. |
| Archive extraction | Read members without extracting, or check each path stays inside the target folder; Python 3.12+ `tarfile` `filter="data"`. |
| No timeouts | Add one to every network call. |
| Unbounded download | Stream with a byte cap; for archives, also cap unpacked size and entry count. |
| Unescaped output | Escape for the destination format: `&`, `<` and `>` for Slack; backslashes, backticks and pipe characters for Markdown tables; HTML entities for HTML; a leading apostrophe for spreadsheet cells that start with `=`, `+`, `-` or `@`. |
| `chmod 777` in docs | Owner-only permissions (`700` folders, `600` secret files), owned by the user the job runs as. |
| Container runs as root | Set a non-root user, drop capabilities, read-only root filesystem, no service account token. |
