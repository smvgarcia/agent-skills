---
name: efficient-tool-builder
description: A cost-efficient workflow for building a script, CLI tool, automation or small code repository with the user over a conversation. It agrees the requirements up front, builds everything before reviewing, verifies at a depth the user chooses, writes docs once at the end, and hands off to a fresh conversation at milestones. Use this whenever the user wants to create or extend a tool, script, scheduled job, CI check, Slack/notification bot or small repo, and especially when they mention keeping compute, cost, tokens or conversation length down, or say "like last time" about building a tool.
license: Apache-2.0
compatibility: Works best in agents that can create and edit files and run code. Without them, the agent can still plan and write the tool, but the user runs the verification steps.
metadata:
  author: smvgarcia
  ai-assistance: Drafted with Claude; designed, directed and edited by smvgarcia
  version: "0.2.0"
  category: development
---

# Efficient tool builder

Build a script, CLI tool, automation or small repo with the user in as few, cheap turns as possible: agree the brief once, build before reviewing, verify at the depth the user chose, and hand off at milestones.

Long builds get expensive in three ways: rework from decisions that change midway, repeated full-project passes, and a growing conversation history. Each section below targets one of these.

## 1. Kickoff: agree the brief in one round

Before writing any code, settle the decisions that are expensive to change later. Ask them in **one** message. Skip anything the user has already answered.

**How to ask:**
- **Number the questions and write every one out in the message text.** If a tappable-options tool is available, use it only for the simple multiple-choice questions, and still list them in the text. A typed reply can make the buttons disappear, but the written list stays.
- **Ask open questions in words only,** not as buttons.
- **Suggest a default** for any question that has a sensible one, so the user can answer "defaults are fine".

1. **What it does:** inputs, outputs, and one example of the expected result.
2. **Home:**
   - a standalone repo (whose account? what name?)
   - inside an existing repo
   - just a local script
3. **Audience:** just the user, their team, or the public. This sets the tone and depth of the docs.
4. **Environment:**
   - the user's OS
   - Python (or other) version
   - which external services the tool calls, and whether the user or Claude will run the steps that need network access
5. **Deliverables:** the core script, plus optional extras (scheduled job, Slack or other notifications, CI check, a second helper tool). Mark which extras are wanted *now* and which are just ideas.
6. **Tests:** none, a lean suite covering only the risky logic (the recommended default), or thorough.
7. **Verification depth** (see section 3): light, standard or full.
8. **License,** if the code will be public. Suggest Apache-2.0 or MIT.

**Until every question is answered:**
- **A follow-up question is not an answer.** If the user asks about one question (what something means, why it matters), answer that, then show every question that's still open, by number.
- **Never decide silently.** Proceed only once each question is answered, or the user says something like "use your defaults". Even then, list the defaults you're using in one line each, so the user can correct one.
- **Carry open questions forward.** End every reply with the still-open questions, by number, until each is answered or explicitly left to you.

Then reply with a **short plan**: the file layout, key design decisions, and anything deliberately left out. Get one confirmation before building. Changing the plan is cheap; changing built code isn't.

## 2. Build: features first, polish last

- **Build every agreed feature before any review or docs pass.** Don't update the README after each feature: write the docs once, when the features are stable.
- **Edit in place.** Make targeted edits (e.g. str_replace) rather than rewriting whole files, and never reprint whole files in chat. Present the files for download, and in chat show only the changed sections.
- **Fail fast on environment limits.** If the sandbox can't reach a needed service (blocked domain, API rate limit), say so in one line and write the code for the user to run. Don't build a workaround or a fake, unless that fake doubles as a test.
- **Don't wait to be asked about real problems.** If a decision clearly needs revisiting (a bug, a security issue, a design that won't fit), raise it right away in one or two sentences with a recommendation, rather than silently expanding scope.
- **Keep one source of truth.** A shared module and its importers, not copies of the same code in several places.

### Defaults for small tools, unless the brief says otherwise

- **Interface:**
  - argparse, with `--help` text that comes from the module docstring
  - exit codes `0` OK, `1` check/findings failed, `2` error
  - logs to stderr and results to stdout, so `--json` output stays parseable
- **Options:**
  - `--json` for anything other tools might consume
  - `--dry-run` for anything that posts, sends or writes to an external service
- **Secrets:** taken from environment variables only, never logged, and not included in exception messages.
- **Comments:** each script starts with a short "design notes for maintainers" block (why it's built this way, and which names other files depend on), plus inline comments only where the code isn't obvious.
- **Docs:**
  - a README with purpose, quick start, file map, options, limitations, and license
  - a separate how-to guide only if the audience includes beginners

## 3. Verification tiers

Default to the tier the user chose at kickoff. If they didn't choose, use **light** for drafts and suggest **full** before anything is published or scheduled.

| Tier | What to run |
|---|---|
| **Light** | Lint, plus one run against real data (or the user runs it, if Claude can't reach the data). |
| **Standard** | Light, plus the test suite, plus one run of each deployment path (e.g. the cron wrapper with `--dry-run`). |
| **Full** | Standard, plus end-to-end runs against fakes of external services, plus reinjecting known bugs to prove the tests catch them. Use this before a public release or an unattended scheduled job. |

Report the results in a few lines: what ran, what passed, anything that couldn't be checked and why.

## 4. Review and docs: once, and scoped

- **When features are done,** do one review pass covering bugs, inconsistencies, unclear names, and stale or inaccurate comments. Then do one docs pass.
- **For later small changes,** review only the files that changed. Say that the review was scoped.
- **List findings briefly** (what's wrong and why it matters), fix them, then summarize. Don't re-read files that the current change doesn't touch.

## 5. Keep the conversation short

- **At each milestone** (core tool working, extras done, published), offer a **handoff summary** and suggest continuing in a new conversation once this one is long. Use the template in `references/handoff-template.md`. It keeps the context while dropping the growing history cost.
- **For routine follow-ups** like renames, small doc edits or adding a flag, mention once that a smaller model handles them well and costs less.
- **For work inside a local repository,** mention once that Claude Code can edit files and run tests directly on the user's machine (with real network access), which removes copy, paste and download steps.

Mention each of these tips once at most. Repeating them gets in the way.

## 6. Final delivery

1. Present every file the user needs, laid out as it should appear in the destination (e.g. a folder that mirrors the repo).
2. Give a short "how to apply" list: which files go where, and what to edit rather than replace.
3. Offer the handoff summary.
