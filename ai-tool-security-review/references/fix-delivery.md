# Making and delivering fixes

Read this at steps 11 and 12, only after the maintainer has asked for fixes.

## Contents

1. Working rules
2. Pinning
3. Files worth adding
4. Verifying the fixes
5. Delivering a patch
6. "If this is already running somewhere"
7. What's left for the maintainer

## 1. Working rules

- Branch off `DEFAULT_BRANCH`: `git checkout -b security-hardening`.
- Change only what the review called for. Don't refactor, rename or reformat unrelated code.
- Match the existing style, comment depth and docs tone. If the code has "design notes" comments, update them when the design changes.
- One fix, one test, where a test is possible. Use the patterns in `pitfalls.md` ("Fixes that usually apply").
- If an existing test breaks because it mocked the old behaviour, update the mock. Don't weaken the fix to fit the mock.
- Don't change attribution or security wording in the docs until the maintainer approves the text (`attribution.md`). Factual doc updates that the fix requires, such as a new install command, are fine.

## 2. Pinning

Pin everything you add, and say anything you couldn't pin and why.

| What | How |
|---|---|
| Python packages for unattended runs | `pip install pip-tools`, then `pip-compile --generate-hashes --strip-extras --output-file requirements-lock.txt requirements.txt`. Install with `pip install --require-hashes -r requirements-lock.txt`. Name it `requirements-lock.txt` so Dependabot recognises it. Keep `requirements.txt` unpinned for people running it by hand. |
| Node packages | Commit `package-lock.json`; install with `npm ci`. |
| GitHub Actions | Full commit SHA with the version as a comment: `uses: actions/checkout@<40-char-sha>  # v7.0.1`. Get the SHA with `git ls-remote --tags https://github.com/actions/checkout` (use the `^{}` line for annotated tags). |
| Container images | By digest: `python:3.13-slim@sha256:…`. Get it with `docker pull <image>` or `docker buildx imagetools inspect <image>`. If you can't reach the registry, leave the tag and tell the maintainer how. |

## 3. Files worth adding

Add these when the review recommends them. Check the repo's `DEFAULT_BRANCH` name before writing it into any of them.

**`SECURITY.md`:** how to report a problem privately (the repo's Security tab → Report a vulnerability, which needs private vulnerability reporting turned on), which versions get fixes, and a short note on what the tool trusts.

**`.github/dependabot.yml`:**

```yaml
version: 2
updates:
  - package-ecosystem: "pip"        # or npm, cargo, gomod, bundler
    directory: "/"
    schedule:
      interval: "weekly"
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
```

**A test workflow, `.github/workflows/tests.yml`:** runs on `pull_request` and on pushes to `DEFAULT_BRANCH`; top-level `permissions: contents: read`; actions pinned to SHAs; `persist-credentials: false` on checkout; a `timeout-minutes`; installs from the lock file if there is one.

## 4. Verifying the fixes

Run all of these, and report each result:

1. The whole test suite. Compare with the step 7 baseline.
2. The tool itself, as in `tool-commands.md` section 6.
3. `scripts/quick_scan.sh` again: no new leads from your changes.
4. Syntax checks for anything without tests: `bash -n` for shell scripts, a YAML parse for workflows and manifests.
5. A lock file, if you made one: install it with `--require-hashes` in a fresh environment.
6. The patch applies: clone `DEFAULT_BRANCH` fresh, `git am` the patch, run the tests there.

If something can't be verified (a service you can't reach, a registry you can't query), say which fix is unverified and how the maintainer can check it.

## 5. Delivering a patch

1. Commit on the branch with a clear message.
2. `git format-patch <DEFAULT_BRANCH> --stdout > security-hardening.patch`
3. Also make a ZIP of the updated repo, as a fallback for maintainers who'd rather compare files.
4. Give the maintainer these steps, with the real branch name and file name, and the patch in the folder above their clone:

```
git checkout <DEFAULT_BRANCH> && git pull
git checkout -b security-hardening
git am ../security-hardening.patch
git push -u origin security-hardening
```

Then: "Open a pull request on GitHub. If a test workflow was added, this is also its first run."

**If a fix removed a secret, the patch still contains it.** A patch shows removed lines as well as added ones, so the old secret appears in it, and in the ZIP's git history if you include `.git`. Tell the maintainer plainly: don't attach the patch to a public issue, pull request comment or chat; apply it locally and push the branch instead. The secret must still be revoked, since it's also in the repo's history. Check with `grep` that no *new* secret appears in the patch.

## 6. "If this is already running somewhere"

Add this note whenever a fix changes file names, install commands, environment variables, configuration or deployment files. For each place the tool runs, say exactly what to redo, in order. For example:

> **Cron:** add `STATUS_PAGE_TOKEN=…` (the new token) to `slack.env`, then rerun the `pip install --require-hashes …` line once.
> **Kubernetes:** recreate the ConfigMap with the new command in the README, then apply the new `cronjob.yaml`. Apply both together, or the next run will fail.

## 7. What's left for the maintainer

End the delivery with a short list:

- The settings from step 8, for the maintainer to check.
- The attribution question from step 9, if not yet answered.
- Revoking any exposed secret, if not yet done.
- Anything you couldn't pin, run or verify.
