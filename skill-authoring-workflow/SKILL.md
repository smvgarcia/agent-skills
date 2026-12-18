---
name: skill-authoring-workflow
description: >-
  Guides an author, often not a developer, through creating or updating an
  agent skill: an interview that keeps unanswered questions visible, a careful
  reading of any guidance documents confirmed with the author before building
  on them, a package that follows the target repo's conventions and the Agent
  Skills format, behavior and trigger tests, validation, and delivery as a
  patch and a .skill file. Asks the author how to describe the AI's role rather
  than guessing. Use this whenever someone wants to make, write, design,
  package or improve a skill, a SKILL.md, or a skills repo entry, or says
  "like we did for the last skill", even if they don't use the word "skill"
  and describe it as reusable instructions for an agent.
  Trigger terms: create a skill, new skill, SKILL.md, agent skill, skill
  package, .skill file, skill evals, update my skill, skills repo.
license: Apache-2.0
compatibility: >-
  Works best in agents that can clone a repository, fetch web pages and run
  shell commands (git, Python 3, zip). Without them, the agent can still draft
  the skill, but the author runs the checks and packaging.
metadata:
  author: smvgarcia
  ai-assistance: Drafted with Claude; designed, directed and edited by smvgarcia
  version: "0.4.0"
  category: development
---

<!-- human-review: edited, smvgarcia, 2026-12-16 -->

# Skill authoring workflow

Create or update an agent skill with its author: agree what it should do, read any guidance it should follow and confirm that reading, draft a package that fits the target repo, write tests, check it, and deliver it in a form the author can apply in a few steps.

This file sets the order of the work: the inputs, each step, how to check it, and what to do when it fails. Each step names the file in `references/` to read at that point. Everything needed is in this skill's folder.

## When to use

- The author wants a new skill: "make a skill that…", "turn what we just did into a skill", "write a SKILL.md for…".
- The author wants to change an existing skill: fix behaviour, add a rule, add tests, restructure it.
- The author wants a skill to follow a particular guide, article or set of example skills.

## When not to use

- The author wants the task done once, not a reusable skill. Do the task.
- Questions about what skills are or how to install one. Answer them directly.
- Building a tool or script that isn't a skill. Use a tool-building workflow such as `efficient-tool-builder`, if available.

## Terms used in this skill

- **Author:** the person creating the skill. Assume they aren't a developer unless they say otherwise.
- **Target repo:** the repository the skill will be added to. It may be absent (a standalone skill).
- **Package:** the whole skill folder: `SKILL.md`, references, scripts, assets and tests. A `.skill` file is a ZIP of it.
- **Guidance:** any document, article or example the author wants the skill to follow.
- **Open questions:** questions the author hasn't answered or explicitly left to you. They stay visible until resolved.
- **Observed:** something you saw directly (in the repo, a fetched page, a command's output). Never present anything else as observed.

## Parameters

Settle these before step 4. Don't ask the author for anything you can find out yourself.

| Parameter | How to get it | If you can't |
|---|---|---|
| `TASK` | The interview (step 1). | Ask. Stop until you have it. |
| `MODE` | `new` or `update`: whether the skill already exists. | Ask in the interview. |
| `TARGET_REPO` | A URL or path from the author. | Treat the skill as standalone, and say so in the plan. |
| `DEFAULT_BRANCH` | `git remote show origin` on the target repo. | Write "the default branch" and ask. Never write `main` or `master` unless observed. |
| `CONVENTIONS` | Step 2. | Use the Agent Skills format and `references/skill-structure.md`, and say no conventions were found. |
| `GUIDANCE` | The interview, and documents the author shares. | None: skip step 3. |
| `SKILL_NAME` | Proposed in the interview, chosen by the author. | Use your first suggestion only once the author agrees. |
| `CAPABILITIES` | What you can do here: shell, network, which hosts. Try a harmless command (`git --version`). | Fall back as each step says, and tell the author which checks they'll need to run. |

## Workflow

Do the steps in order. Each step has **Do**, **Check**, and where needed **If it fails**.

Throughout: keep the open questions visible. End every reply with any that are still open, by number, until each is answered or explicitly left to you. A follow-up question from the author is not an answer.

### Step 1: Interview

**Do:**
1. Read `references/interview.md`.
2. Ask the questions that matter for this skill in one message: numbered, every question written out in the text, open questions in words, and a suggested default wherever there's a sensible one.
3. Answer any follow-up questions, then show every question still open, by number.

**Check:** every question is answered, or the author has said to use your defaults and you've listed the defaults you're using.

**If it fails:**
- The author asks about a question instead of answering it: answer, then show all open questions again.
- The author goes quiet on some questions: don't decide for them. Ask again at the end of your next reply.
- `references/interview.md` can't be read: ask at least the task, where it will live, any guidance to follow, and whether to write tests.

### Step 2: Read the target repo's conventions

**Do:**
1. Read `references/conventions.md`.
2. Clone or open `TARGET_REPO` and read every existing skill in full, including its references, scripts and tests, plus the catalog file, any release workflow, and any conventions file at the repo root, such as `CONTRIBUTING.md` (section 1).
3. If the target repo contains a folder for this skill (a `SKILL.md` whose `name` is `skill-authoring-workflow`), run the drift check in section 7.
4. Write the conventions summary from `references/conventions.md` section 6.
5. Check the format rules (section 2) and naming (section 3). Note any existing skill that breaks a format rule.
6. If `MODE` is `update`, or the work changes any file that already exists, read `references/protected-files.md` and do sections 1 to 4 before proposing changes: work from the latest default branch, check for human edits, and check unmerged branches.

**Check:** the summary is written, with "not found" where something doesn't exist, and `DEFAULT_BRANCH` is observed. Any difference between a root conventions file and the skills, or found by the drift check, is in the open questions, and no file has been changed to resolve it.

**If it fails:**
- The repo can't be cloned (private, misspelled, blocked): ask for access, a ZIP, or the path to a local copy. Don't guess its conventions.
- The repo has no skills yet: use the format rules and `references/skill-structure.md`, and say so.
- `references/conventions.md` can't be read: at minimum, copy the frontmatter fields and folder layout of the repo's existing skills, and use only the frontmatter fields `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`.
- The root conventions file says one thing and the existing skills do another: list each difference and ask which to follow. Don't pick one.
- The drift check finds differences: list them and ask which side is right for each. Change neither file until the author answers.

### Step 3: Read the guidance and confirm your reading

Skip this step if there's no guidance.

**Do:**
1. Read `references/guidance-research.md`.
2. Fetch each document in full. Read the sections around the one the author pointed to.
3. Read the guidance against the examples it describes or links to, especially how published skills are actually structured.
4. Tell the author, in your own words, what you understand the guidance to require of this skill, what you're unsure of, and any conflict with their other requirements. Ask them to confirm or correct it.

**Check:** the author has confirmed or corrected your reading.

**If it fails:**
- A document can't be fetched, or only fragments come back: say which and why, and ask the author to paste the relevant section.
- The author says you misread it: restate the corrected reading, list what you'd already built on the old reading, and say what will change before changing it.
- Guidance conflicts with the repo's conventions or the format: present the options and let the author choose.

### Step 4: Plan and confirm

**Do:** reply with a short plan:
- the folder layout, with one line per file saying what it holds
- which step of the new skill reads which reference file
- the conventions summary from step 2
- the tests you'll write, one line each
- anything deliberately left out

**Check:** the author has confirmed the plan, or said what to change.

### Step 5: Draft `SKILL.md`

**Do:**
1. Read `references/skill-structure.md`.
2. Write the frontmatter, following the repo's conventions and the format rules. Put the attribution placeholder from `references/attribution.md` section 2 wherever the repo describes the AI's role.
3. Write the description (`references/skill-structure.md` section 2).
4. Write the body sections in order, with each workflow step's Do / Check / If it fails, naming the reference file to read at that step.

**Check:** `SKILL.md` is under about 500 lines; every step that needs detail names a reference file; each of those steps says what to do if that file can't be read.

### Step 6: Draft the references and scripts

**Do:**
1. Write each reference file named in `SKILL.md`, starting with which step reads it and a contents list (`references/skill-structure.md` section 5).
2. Write any scripts (section 6), and test each one on real inputs, including one that should fail.
3. Copy into this package any shared file it needs, rather than pointing to another skill.

**Check:** every file `SKILL.md` names exists; every file in `references/` and `scripts/` is named in `SKILL.md`; each script has been run.

### Step 7: Write the tests

**Do:**
1. Read `references/evals.md`.
2. Write trigger tests, including near-misses, and behavior tests for each stage and each important failure path, in the repo's format.
3. Write any fixtures, using fake secrets in made-up formats only.
4. Write or update the evals README.

**Check:** every expectation is specific and observable; every file a test lists exists; setup notes are in `expected_output` or the README, not in expectations.

### Step 8: Ask how to describe the AI's role

**Do:**
1. Read `references/attribution.md`.
2. Check where the repo describes AI involvement (for example an `ai-assistance` key in `metadata`, or the catalog entry).
3. Draft wording from what happened in the conversation, and add the question, with the draft, to the open questions.
4. Keep the placeholder in place until the author answers. If they don't want an attribution line, remove the key.

**Check:** the question has been asked; no wording about the AI's role is in the package unless the author approved it.

**If `references/attribution.md` can't be read:** still ask, with a one-line draft, and use the placeholder `TODO, waiting for the author's wording` until they answer.

### Step 9: Check the package

**Do:**
1. Run `python3 scripts/check_skill.py <skill-folder> --catalog <catalog-file>` (leave out `--catalog` if there isn't one). For an update, add `--protected <repo-folder> --base <DEFAULT_BRANCH>`.
2. Run the specification's validator if you can: `pip install skills-ref`, then `agentskills validate <skill-folder>`.
3. Fix every ERROR. Read every WARN and fix it, or tell the author why it's fine. A pending attribution placeholder is expected until step 8 is answered.
4. Review new and changed text for wording that Gemini might refuse to save, and offer the author the choice for each passage (`references/conventions.md` section 4).

**Check:** both checks pass, apart from WARN lines you've explained.

**If it fails:**
- Python, PyYAML or the validator can't be installed: say which check didn't run, and give the author the commands.
- The validator and `check_skill.py` disagree: the validator wins for the format; tell the author about the difference.

### Step 10: Run the tests (only if the author asks)

**Do:** follow `references/evals.md` section 7: say up front that results from this conversation are weak evidence, run each behavior test as if new, save the results outside the skill, grade honestly, note where your own context leaked in, and report problems the tests found. Tell the author about `skill-creator` as described in section 8.

**Check:** the report includes the weak-evidence caveat, per-test results, and suggested changes, and no changes have been made without the author's agreement.

### Step 11: Deliver

**Do:**
1. Read `references/delivery.md`.
2. Add the catalog entry, if the repo has a catalog.
3. Follow `references/protected-files.md` section 8. Commit only the skill folder, the catalog file, and any root conventions file the author agreed to change, with an `AI-Assisted:` trailer, on a branch off `DEFAULT_BRANCH`, check the commit's file list, make the patch, and check it applies to a fresh clone.
4. Build the `.skill` file with `bash scripts/package_skill.sh <skill-folder> <output-folder>`, and a ZIP of the folder.
5. Present the three files with the apply steps, and list what stays manual: any open questions (including attribution), running the tests in a fresh setting, and publishing a release. If the change touches a protected file, include the review-marker reminder from `references/attribution.md` section 6.

**Check:** the patch applies cleanly to a fresh clone of `DEFAULT_BRANCH`, and `scripts/check_skill.py` passes there.

**If it fails:** if the patch doesn't apply cleanly, regenerate it from a branch based on the latest default branch, and check again.

### Step 12: Update after feedback

**Do:** follow `references/delivery.md` section 6: make the change on the same branch, update the matching tests in the same commit, amend or add a commit depending on whether the author has applied the earlier patch, bump the version if the repo uses one, and re-run step 9 and step 11.

**Check:** the new deliverables pass step 9 and step 11's checks, and you've told the author whether the new patch replaces the earlier one.

## Follow-up questions

Authors often ask what a term means, why the skill is structured a certain way, or whether something will work in another agent. Answer plainly, then show any open questions again. If the answer changes an earlier decision, say what it affects before changing anything.

## Common mistakes

- Deciding unanswered questions for the author, or letting a follow-up question hide the rest.
- Building on a reading of guidance the author hasn't confirmed, or reading guidance without checking its examples.
- Moving everything into `SKILL.md` when the package, with step-anchored references, is the unit.
- Writing `main` or `master` before observing the default branch.
- Frontmatter fields outside the six allowed, a description over 1024 characters, or angle brackets in the frontmatter.
- A `name` that doesn't match the folder, or is close to a well-known skill's name.
- Filling in the AI's role before the author has described it.
- Expectations that can't be marked pass or fail, or setup notes written as expectations.
- Fixtures with real-looking secrets.
- Presenting tests run in the same conversation as proof the skill works.
- Forgetting the catalog entry, or the "if this replaces an earlier patch" note.
- Treating this skill's own `references/conventions.md` as the target repo's conventions file, or resolving a drift difference without asking.
- Rewriting a file the author has edited, working from an installed or earlier copy, or setting a review marker yourself.

## References

| Document | Read at | Contents |
|---|---|---|
| `references/interview.md` | Step 1 | How to ask, keeping questions open, the question list with defaults, updates to existing skills, an example message |
| `references/conventions.md` | Steps 2 and 9 | Detecting a repo's conventions, the Agent Skills format rules, naming, agent-specific limits (including Gemini's packaging and content check), the conventions summary template, the drift check when the target repo contains this skill |
| `references/guidance-research.md` | Step 3 | Getting full text, reading against examples, confirming your reading, conflicts, failure table |
| `references/skill-structure.md` | Steps 5 and 6 | Folder layout, writing the description, `SKILL.md` sections, step format, reference files, scripts, style, a template |
| `references/evals.md` | Steps 7 and 10 | Test formats, trigger and behavior tests, writing expectations, fixtures, the evals README, running tests here, handing off to `skill-creator` |
| `references/attribution.md` | Step 8; steps 11 and 12 | Where attribution appears, the placeholder, what to ask, wording rules, draft wording, reminding the author about review markers |
| `references/protected-files.md` | Steps 2, 11 and 12 | Which files are protected, starting from the latest default branch, the human-edit check, unmerged branches, diff proposals, minimal changes, the last-pass review, before delivery, commit trailers, review markers |
| `references/delivery.md` | Steps 11 and 12 | Deliverables, the catalog entry, making and checking the patch, packaging, instructions for the author, updates, what stays manual |
| `scripts/check_skill.py` | Step 9 | Read-only checker: format rules, broken or unmentioned file links, TODOs, test files, catalog entry, and with `--protected`, changes to protected files |
| `scripts/package_skill.sh` | Step 11 | Builds the `.skill` file, leaving out `evals/` |

## Related skills

- **efficient-tool-builder:** for building a script or tool rather than a skill, or the tool a skill will run.
- **ai-tool-security-review:** for reviewing any scripts the new skill includes, if they handle secrets, downloads or untrusted input.
- **skill-creator** (Anthropic, optional): for running tests with independent helpers and tuning the description. See `references/evals.md` section 8.
