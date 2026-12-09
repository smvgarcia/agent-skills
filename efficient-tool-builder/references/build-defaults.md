# Defaults for small tools

Read this at step 3, and for the docs at step 5. Apply these unless the brief says otherwise.

## Contents

1. Interface
2. Options
3. Secrets
4. Comments
5. Docs

## 1. Interface

- argparse, with `--help` text that comes from the module docstring.
- Exit codes: `0` OK, `1` check or findings failed, `2` error.
- Logs to stderr and results to stdout, so `--json` output stays parseable.

## 2. Options

- `--json` for anything other tools might consume.
- `--dry-run` for anything that posts, sends or writes to an external service.

## 3. Secrets

Taken from environment variables only, never logged, and not included in exception messages.

## 4. Comments

Each script starts with a short "design notes for maintainers" block: why it's built this way, and which names other files depend on. Add inline comments only where the code isn't obvious.

## 5. Docs

- A README with purpose, quick start, file map, options, limitations, and license.
- A separate how-to guide only if the audience includes beginners.
