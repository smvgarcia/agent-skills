---
name: efficient-tool-builder
description: >-
  A cost-efficient workflow for building a script, CLI tool, automation or
  small code repository with the user over a conversation. It agrees the
  requirements up front, builds everything before reviewing, verifies at a
  depth the user chooses, writes docs once at the end, and hands off to a fresh
  conversation at milestones. Use this whenever the user wants to create or
  extend a tool, script, scheduled job, CI check, Slack/notification bot or
  small repo, and especially when they mention keeping compute, cost, tokens or
  conversation length down, or say "like last time" about building a tool.
  Trigger terms: build a script, CLI tool, automation, cron job, scheduled
  job, CI check, Slack bot, small repo, add a flag, keep costs down, save
  tokens, like last time.
license: Apache-2.0
compatibility: Works best in agents that can create and edit files and run code. Without them, the agent can still plan and write the tool, but the user runs the verification steps.
metadata:
  author: smvgarcia
  ai-assistance: Drafted with Claude; designed, directed and reviewed by smvgarcia
  version: "0.3.0"
  category: development
---

# Efficient tool builder

Build a script, CLI tool, automation or small repo with the user in as few, cheap turns as possible: agree the brief once, build before reviewing, verify at the depth the user chose, and hand off at milestones.

Long builds get expensive in three ways: rework from decisions that change midway, repeated full-project passes, and a growing conversation history. Each step below targets one of these.

This file sets the order of the work: the inputs, each step, how to check it, and what to do when it fails. Each step names the file in `references/` to read at that point. Everything needed is in this skill's folder.

## When to use

- The user wants to build a new script, CLI tool, scheduled job, CI check, notification bot or small repo.
- The user wants to extend a tool built earlier: a new option, a second helper, a change of behaviour.
- The user mentions keeping cost, tokens or conversation length down, or says "like last time" about building a tool.

## When not to use

- A one-off command or a quick question about code. Answer it directly.
- The user wants a reusable agent skill rather than a tool. Use `skill-authoring-workflow`, if available.
- The user wants a security review of a tool that already exists. Use `ai-tool-security-review`, if available.

## Terms used in this skill

- **Brief:** the agreed answers to the kickoff questions. It's the source of truth for the build.
- **Milestone:** a point where the work is in a stable state: the core tool working, the extras done, or the tool published.
- **Verification tier:** how much checking to do before calling the tool done: light, standard or full (`references/verification.md`).
- **Handoff summary:** a short summary the user can paste into a new conversation to carry on without the old history.
- **Targeted edit:** changing only the lines that need to change, rather than rewriting the whole file.

## Parameters

Settle these in the kickoff (step 1). Skip any the user has already answered.

| Parameter | How to get it | If you can't |
|---|---|---|
| `TASK` | Kickoff question 1: inputs, outputs, and one example of the expected result. | Ask. Stop until you have it. |
| `MODE` | A new tool, or a change to an existing one: from the request and any attached files. | Ask in the kickoff. |
| `HOME` | Kickoff question 2. | Ask. |
| `AUDIENCE` | Kickoff question 3. | Suggest "just you" and ask. |
| `ENVIRONMENT` | Kickoff question 4, including who runs the steps that need network access. | Write the code for the user to run those steps. |
| `DELIVERABLES` | Kickoff question 5: what's wanted now, and what's just an idea. | Build only the core tool, and ask about the extras. |
| `TESTS` | Kickoff question 6. | Suggest a lean suite and ask. |
| `VERIFY_TIER` | Kickoff question 7. | Light for drafts; suggest full before anything is published or scheduled. |
| `LICENSE` | Kickoff question 8, if the code will be public. | Suggest Apache-2.0 or MIT and ask. |

## Workflow

Do the steps in order. Each step has **Do**, **Check**, and where needed **If it fails**.

For a small change to an existing tool (`MODE` is a change, such as a rename, a new flag or a doc edit), skip steps 1 and 2: make the change (step 3), verify it (step 4), and review only what changed (step 5).

Throughout:
- Keep the open questions visible. End every reply with any that are still open, by number, until each is answered or explicitly left to you. A follow-up question from the user is not an answer.
- Give each cost-saving tip at most once in a conversation, because repeating them gets in the way: the handoff summary at milestones (step 6), that a smaller model handles routine follow-ups well and costs less, and, for work inside a local repository, that an agent which works directly in the user's repo, such as Claude Code, can edit files and run tests on their machine with real network access.

### Step 1: Kickoff

Settle the decisions that are expensive to change later, before writing any code.

**Do:**
1. Read `references/kickoff.md`.
2. Ask the kickoff questions in one message: numbered, every question written out in the text, open questions in words, and a suggested default wherever there's a sensible one. Skip anything the user has already answered.
3. Answer any follow-up questions, then show every question still open, by number.

**Check:** every question is answered, or the user has said to use your defaults and you've listed the defaults you're using, one line each.

**If it fails:**
- The user asks about a question instead of answering it: answer, then show all open questions again.
- The user goes quiet on some questions: don't decide for them. Ask again at the end of your next reply.
- `references/kickoff.md` can't be read: ask at least what the tool does, where it will live, how much testing the user wants and the verification tier, and tell the user the full question list wasn't available.

### Step 2: Plan and confirm

Changing the plan is cheap; changing built code isn't.

**Do:** reply with a short plan: the file layout, the key design decisions, and anything deliberately left out.

**Check:** the user has confirmed the plan once, or said what to change.

**If it fails:** the user changes an earlier answer: use the new one, say what it affects in the plan, and ask for confirmation again.

### Step 3: Build

**Do:**
1. Read `references/build-defaults.md`, and apply its defaults unless the brief says otherwise.
2. Build every agreed feature before any review or docs pass. Don't update the README after each feature.
3. Make targeted edits, and never reprint whole files in chat. Present the files for download, and in chat show only the changed sections.
4. Keep one source of truth: a shared module and its importers, not copies of the same code in several places.

**Check:** every feature in the plan is built, and no review or docs pass has been done yet.

**If it fails:**
- The sandbox can't reach a needed service (a blocked domain, an API rate limit): say so in one line and write the code for the user to run. Don't build a workaround or a fake, unless the fake doubles as a test.
- A decision clearly needs revisiting (a bug, a security issue, a design that won't fit): raise it right away in one or two sentences with a recommendation, rather than silently expanding scope.
- `references/build-defaults.md` can't be read: use argparse, exit codes `0` OK, `1` findings or check failed, `2` error, and secrets from environment variables only, never logged. Tell the user the full defaults weren't available.

### Step 4: Verify

**Do:**
1. Read `references/verification.md`.
2. Run the checks for `VERIFY_TIER`.
3. Report the results in a few lines: what ran, what passed, and anything that couldn't be checked and why.

**Check:** every check in the tier has run, or the report says why it couldn't, and the report says nothing passed that didn't.

**If it fails:**
- A check fails: report it plainly. If the cause is a bug in the code you built, fix it with a targeted edit and re-run the check. If fixing it would change an agreed decision, or the check itself looks wrong, ask the user. Don't report the tier as passed until the re-run passes.
- A check needs data or a service you can't reach: give the user the command to run, and say in the report that this part is theirs.
- `references/verification.md` can't be read: use the light tier (lint, plus one run against real data), and tell the user the tier definitions weren't available.

### Step 5: Review and docs

**Do:**
1. When the features are done, do one review pass covering bugs, inconsistencies, unclear names, and stale or inaccurate comments.
2. List the findings briefly (what's wrong and why it matters), fix them, then summarize.
3. Do one docs pass, to the docs defaults in `references/build-defaults.md`.
4. For later small changes, review only the files that changed, and say that the review was scoped.

**Check:** the review covered every file that changed and no file that didn't, and the docs were written once.

### Step 6: Deliver

**Do:**
1. Present every file the user needs, laid out as it should appear in the destination (for example, a folder that mirrors the repo).
2. Give a short "how to apply" list: which files go where, and what to edit rather than replace.
3. Offer a handoff summary, using `references/handoff-template.md`. Offer one at each milestone too, and suggest continuing in a new conversation once this one is long.

**Check:** every file is presented, the apply steps name each file, and a handoff summary has been offered.

**If it fails:** `references/handoff-template.md` can't be read: write the summary with the goal, home, decisions, current layout, status, next steps and preferences, in under about 40 lines.

## Follow-up questions

Users often ask what an option means (a verification tier, a lean test suite), why the work is ordered this way, or whether a step can be skipped. Answer plainly, then show any open questions again. If the answer changes an earlier decision, say what it affects before changing anything.

## Common mistakes

- Spreading the kickoff questions across several turns, or asking what the user already said.
- Deciding unanswered questions for the user, or letting a follow-up question hide the rest.
- Building before the plan is confirmed.
- Updating the README after each feature instead of once at the end.
- Rewriting whole files, or reprinting them in chat.
- Faking a run against a service the sandbox can't reach.
- Reporting verification as passed when a check failed or didn't run.
- Reviewing files the current change doesn't touch.
- Repeating a cost-saving tip.

## References

| Document | Read at | Contents |
|---|---|---|
| `references/kickoff.md` | Step 1 | How to ask, the kickoff questions with defaults, keeping questions open until answered |
| `references/build-defaults.md` | Steps 3 and 5 | Defaults for small tools: interface, options, secrets, comments, docs |
| `references/verification.md` | Step 4 | Choosing a tier, what each tier runs, reporting the results |
| `references/handoff-template.md` | Step 6, and at each milestone | The handoff summary template |

## Related skills

- **ai-tool-security-review:** suggest it before the tool is shared, scheduled to run unattended, or made public.
- **skill-authoring-workflow:** for when the user wants a reusable agent skill rather than a tool.
