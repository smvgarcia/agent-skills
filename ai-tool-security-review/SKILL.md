---
name: ai-tool-security-review
description: >-
  Reviews the security of a small tool, script, bot or app repository that was
  mostly written by an AI, for a maintainer who isn't a developer, and makes
  fixes if asked. Covers the code, git history, dependencies, how the tool is
  deployed (cron, containers, CI) and the GitHub settings around it, explains
  findings in plain language, and asks the maintainer how to describe AI use
  and the security work honestly in the repo's docs. Use this whenever someone
  asks for a security review, security check, audit, hardening, or "is this
  safe / what should I change" for a repo or tool, especially if they say it
  was built with Claude, ChatGPT, Copilot, Cursor or another AI, or that they
  aren't a programmer.
  Trigger terms: security review, security audit, harden, is my tool safe,
  vulnerabilities, leaked secret, GitHub security settings, AI-built tool,
  vibe-coded, not a developer.
license: Apache-2.0
compatibility: >-
  Works best in agents that can clone a repository and run shell commands
  (bash, git, Python or the project's language). Without them, the agent can
  still review files the maintainer attaches, but must say which checks it
  couldn't run.
metadata:
  author: smvgarcia
  ai-assistance: Drafted with Claude; designed, directed and edited by smvgarcia
  version: "0.1.0"
  category: security
---

# AI-built tool security review

Review a small repository that an AI mostly wrote, for a maintainer who can't judge the code. Produce a plain-language report, a list of settings only the maintainer can check, and a question about how to describe AI use and the security work in the docs. Make code fixes only when the maintainer asks.

This file sets the order of the work: the inputs, each step, how to check it, and what to do when it fails. Each step names the file in `references/` to read at that point. Everything needed is in this skill's folder; no step needs anything outside it.

## When to use

- A maintainer asks whether their tool is safe, or asks for a security review, audit, check or hardening.
- The repo is a small tool: a script, CLI, scheduled job, bot, small web app or automation. Usually under a few thousand lines.
- They mention building it with an AI, or say they aren't a developer. Use this skill anyway if they don't, as long as the repo is small.

## When not to use

- Large production systems, or anything needing a formal audit or compliance sign-off (SOC 2, HIPAA, PCI). Say a professional review is needed. You can still point out obvious issues.
- Requests to attack or test systems the maintainer doesn't own.
- Narrow questions that only need an answer ("what is a DDoS?"). Answer them directly.

## Terms used in this skill

Use these words consistently in the report too.

- **Maintainer:** the person who owns the tool and asked for the review. Assume they aren't a developer.
- **Lead:** something that might be a problem (a scan hit, a suspicious pattern). Not reported until checked.
- **Finding:** a lead you checked in context and confirmed is a real issue for this tool.
- **Observed:** you saw it directly (ran it, read it in the repo, got it from an API). **Not observed:** anything else. Never describe something not observed as if it were observed.
- **Severity labels:** **Fix now**, **Fix soon**, **Low**. Defined in step 6.

## Parameters

Settle these before step 3. Get each one the way the table says. Don't ask the maintainer for anything you can find out yourself.

| Parameter | How to get it | If you can't |
|---|---|---|
| `REPO` | A URL, local path or attached files from the maintainer. | Ask for it. Stop until you have it. |
| `DEFAULT_BRANCH` | `git remote show origin` or `git symbolic-ref refs/remotes/origin/HEAD`. | Write "the default branch" and ask. Never write `main` or `master` unless observed. |
| `RUN_CONTEXT` | Where and how the tool runs: by hand, cron, container, CI, a website others reach. Read the README, setup docs, manifests and workflows. | Don't block. Size findings for the likeliest context, state the assumption in the report, and ask about it in the report's questions. |
| `MODE` | `review` (default) or `review-and-fix`. | Use `review`. Make no code changes until the maintainer asks. |
| `CAPABILITIES` | What you can do here: run shell commands, reach the network, reach which hosts. Try a harmless command (`git --version`), and note blocked hosts as you hit them. | Fall back as each step says, and list every skipped check in the report. |

## Workflow

Do the steps in order. Each step has **Do**, **Check** (how you know it's done) and, where needed, **If it fails**.

### Step 1: Get the code

**Do:**
- Clone `REPO` with full history (no `--depth`), or use the attached files.
- List every file. Read the README, setup docs, dependency files, CI workflows, deployment files (Dockerfile, Kubernetes YAML, crontab examples, shell wrappers) and all source code.

**Check:** you can list the files, and `git log` shows the history.

**If it fails:**
- Clone fails with 404 or an auth error: the repo may be private, misspelled or deleted. Ask the maintainer to check the URL, or to attach the files or a ZIP. Report no findings until you have the code.
- Network blocked: ask for attached files, and say the history scan can't run.
- Attached files only, no history: continue, and say in the report that deleted secrets in history couldn't be checked.
- Repo much larger than a small tool (over about 20,000 lines of code): review the entry points, anything handling secrets, input or network, and the deployment files. Say the review was scoped and what was left out.

### Step 2: Record the basic facts

**Do:**
- Find `DEFAULT_BRANCH` and `RUN_CONTEXT` (see Parameters).
- List what the tool touches: network calls (to where, chosen by whom), files read and written, secrets (API keys, webhook URLs, tokens, passwords), shell commands, databases, other people's data.
- List commit authors: `git log --all --format='%an <%ae>' | sort -u`.

**Check:** you can say in two sentences what the tool does, where it runs, and what secrets it uses.

**If it fails:** if the purpose is unclear from the code and docs, ask one question about it in the report rather than guessing.

### Step 3: Sketch the threat model

**Do:** answer these four questions in your notes. They decide severity in step 6.

1. **Untrusted input:** what comes from somewhere the maintainer doesn't control? Downloaded files, URLs or repo names passed as options, form input, API responses, issue or PR text, content passed to an LLM.
2. **Secrets:** where could each secret end up? Repo or history, logs, error messages, chat messages, browser code, CI output, crontabs.
3. **Unattended runs:** what runs without a person watching, and what would someone gain by changing what it runs? Auto-update from the default branch, unpinned packages, CI workflows, container image tags.
4. **Reach:** who can use or reach it? Only the maintainer, their team, or anyone on the internet.

**Check:** each question has an answer, even if it's "none".

### Step 4: Scan for leads

**Do:** run `bash scripts/quick_scan.sh <repo-path>` from this skill's folder. It's read-only. It prints leads from the current files and secret-shaped strings from the whole git history, with secrets masked.

**Check:** the scan printed "Done." Every lead is listed for step 5.

**If it fails:**
- Script missing, or no shell: search the files yourself for the patterns in `references/pitfalls.md`. Without a shell, history can't be checked; say so. `references/tool-commands.md` section 5 lists stronger scanners.
- Hundreds of leads (usually vendored code or `node_modules`): exclude those folders, and say you did.
- Zero leads: continue. A clean scan proves nothing.

### Step 5: Check the code against the pitfalls checklist

**Do:**
1. Read `references/pitfalls.md`.
2. Go through every section that applies to this tool. Its 14 sections, riskiest first: secrets; running untrusted input; dependencies; unattended runs; CI workflows; files and archives; network calls; web apps; tools that call an LLM; output that lands elsewhere; containers; resource limits; claims in docs and comments; personal information.
3. Turn each lead from step 4 into a finding or discard it, by reading the code in context. Then look for the items no scan can find, especially section 13: safety claims in comments and docs that the code doesn't keep.

**Check:** every lead is a finding or discarded, and every applicable section was considered.

**If you find a real secret:**
1. Put it at the top of the report, before anything else.
2. Never print it in full. Give its type, file and first 4 characters.
3. The fix is to revoke it at the service that issued it and create a new one. Removing it from history is optional afterward, and doesn't help if the repo was ever public.

**If `references/pitfalls.md` can't be read:** use the section list in item 2 above as the checklist, and say in the report that the detailed checklist wasn't available.

### Step 6: Assign severity

**Do:** give each finding one label, judged against the threat model from step 3.

| Label | Use when |
|---|---|
| **Fix now** | Someone outside could plausibly run code, take over the account or repo, use a secret, or reach other people's data. Also: any real secret in the repo or history. |
| **Fix soon** | Real harm is possible but needs an unusual situation, or the harm is an outage rather than a break-in. Unpinned dependencies in unattended jobs usually land here. |
| **Low** | Cosmetic, defence in depth, or only possible if the maintainer does something odd to themselves. |

**Check:** for every label you can say in one sentence why it isn't the label above or below it. That sentence goes in the report.

### Step 7: Run what you can

**Do:** read `references/tool-commands.md`, then:
1. Run the project's tests. Record how many pass. Failures before any change are the baseline.
2. Run the dependency audit for the language.
3. Check each dependency exists on its registry and is the intended project. AI tools sometimes invent plausible package names, and attackers register them.
4. Run the tool once, only if it's safe: never with real secrets, never posting to real channels or services.

**Check:** you can list each command you ran and its result.

**If it fails:** follow `references/tool-commands.md` section 7. In every case, say in the report which check didn't run and give the maintainer the command.

### Step 8: List the settings the maintainer must check

**Do:**
1. Read `references/github-settings.md`.
2. Observe what you can (default branch, visibility, license) and note what you couldn't, and why.
3. Choose the settings that apply to this tool. Write each as an instruction to check it, with where to find it and one sentence on why it matters for this tool.
4. Add the "outside GitHub" checks that apply (secret file permissions on the server, who receives the tool's output).

**Check:** no sentence in the report says or implies a setting is on or off unless you observed it.

**If `references/github-settings.md` can't be read:** at minimum, tell the maintainer to check two-factor authentication on their account, branch protection on the default branch, secret scanning with push protection, and Dependabot alerts, and say you couldn't observe any of them.

### Step 9: Ask how to describe AI use and the security work

Always do this, even if the maintainer didn't bring it up.

**Do:**
1. Read `references/attribution.md`.
2. Read what the repo's docs already say about AI use and security.
3. Draft wording from what actually happened, following the rules in `references/attribution.md` section 2: who did what, whether a person reviewed the code, that an AI review isn't independent, each change at its real strength and scope, no implied endorsement, only confirmed settings, only merged changes, dated.
4. Put a direct question in the report asking how they want to describe it, with the draft.

**Check:** the report has the question and the draft, and no attribution or security wording in their docs has been changed without their approval.

**If `references/attribution.md` can't be read:** still ask the question, and keep the draft to who did what, that the review was done by an AI and isn't independent, and the specific changes with their scope.

### Step 10: Write the report

**Do:** read `references/report-template.md` and write the report in the chat, in its section order. The order, in short: urgent (if any); do these first (if more than three findings); overall; already done well; settings to check; findings, riskiest first; smaller things; privacy note; describing this work in your docs; limits of this review; questions; offer to make fixes.

**Check:** run the "Check before sending" list in `references/report-template.md` section 4. In short: names and commands match this repo; every "ran" or "verified" is true; no secret in full; fixes at their real strength; no unobserved setting described as on or off; the attribution question is there; the "not an independent review" line is there; a report with more than three findings opens with "Do these first".

### Step 11: Make fixes (only when the maintainer asks)

**Do:** read `references/fix-delivery.md`, then:
1. Branch off `DEFAULT_BRANCH`.
2. Make only the fixes the review called for, matching the existing style. Add a test for each where possible.
3. Pin everything you add (lock file with hashes for unattended runs, actions by full commit SHA). Say what you couldn't pin.
4. Leave attribution and security wording in the docs alone until the maintainer approves the text from step 9.

**Check:** everything in `references/fix-delivery.md` section 4 passes: the whole test suite, the tool runs, the scan shows no new leads, and syntax checks pass for anything without tests.

**If it fails:**
- An existing test breaks because it mocked the old behaviour: update the mock, not the fix.
- A test that also failed in the step 7 baseline: leave it, and say so.
- A fix can't be verified here: say which one and how the maintainer can check it.

### Step 12: Deliver the fixes

**Do:** follow `references/fix-delivery.md` sections 5 to 7:
1. A patch (`git format-patch <DEFAULT_BRANCH> --stdout`) and a ZIP of the updated repo.
2. If a fix removed a secret, warn the maintainer that the patch still contains it on its removed lines, so they shouldn't share the patch publicly.
3. Step-by-step commands to apply the patch on a new branch and open a pull request.
4. An "if this is already running somewhere" note for any change to file names, install commands, configuration or deployment files.
5. What's left for the maintainer: settings to check, the attribution question, revoking exposed secrets, anything unverified.

**Check:** the patch applies cleanly to a fresh clone of `DEFAULT_BRANCH`, and the tests pass there.

## Follow-up questions

Maintainers often ask what a term means, or whether a sentence about the work is accurate. Answer plainly. For wording about the work, check it against `references/attribution.md` sections 2 and 3, and correct overstatements gently, including your own.

## Common mistakes

- Writing `master` or `main` before checking which one the repo uses.
- Saying a GitHub setting is on or off without observing it.
- Trusting a comment or README claim instead of checking the code.
- Reporting every scan hit as a finding, or inflating Low issues to look thorough.
- Printing a full secret in the report.
- Running the tool with real credentials, or posting to a real channel, to "test" it.
- Calling an AI review independent, or calling the tool "secure" or "audited".
- Editing the maintainer's attribution or security wording without their approval.

## References

| Document | Read at | Contents |
|---|---|---|
| `references/pitfalls.md` | Step 5; step 11 for fixes | The 14-section checklist, riskiest first, and the usual fix for each kind of finding |
| `references/tool-commands.md` | Step 7; step 4 if the scan can't run | Test, audit and secret-scan commands by language, registry checks, running the tool safely, what to do when a command can't run |
| `references/github-settings.md` | Step 8 | What can and can't be observed, the settings table with where to find each one, how to word them, checks outside GitHub |
| `references/attribution.md` | Step 9; step 12 | What to ask, wording rules, words to avoid, draft wording, correcting a maintainer's sentence |
| `references/report-template.md` | Step 10 | Section order, how to write a finding, plain-language rules, the check before sending |
| `references/fix-delivery.md` | Steps 11 and 12 | Working rules, pinning, files worth adding, verification, patch delivery, notes for running deployments |
| `scripts/quick_scan.sh` | Step 4; step 11 to recheck | Read-only red-flag scan of current files and git history, with secrets masked |

## Related skills

- **efficient-tool-builder:** for building or extending the tool after the review, at a chosen verification depth.
