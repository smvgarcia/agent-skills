<!-- human-review: edited, smvgarcia, 2026-12-15 -->

# Contributing

This file describes how the skills in this repo are built, and why. It's for anyone adding a skill here, and for anyone who wants to borrow the approach for their own skills.

Issues are welcome: a skill that misbehaves, a confusing instruction, an idea for a new skill. If you'd like to open a pull request, please open an issue first so we can agree on the change.

The easiest way to follow these conventions is to use the [`skill-authoring-workflow`](skill-authoring-workflow/) skill, which builds them in. The links below point to the parts of that skill that cover each convention in detail.

## What a skill is

- **A skill is the whole package:** a top-level folder with `SKILL.md`, plus `references/`, `scripts/` and `evals/` as needed. `SKILL.md` sets the inputs and the order of the steps; detail lives in reference files. **Why:** the agent loads all of `SKILL.md` at once, so it stays short, and each step reads only the detail it needs.
- **One task per skill.** As stated. **Why:** a skill that covers a whole topic recreates the problem it's meant to solve, scattered instructions the agent has to piece together.
- **The `name` matches the folder name.** As stated. **Why:** skill tools expect it, and the release workflow stops if they differ.
- **Each skill works on its own.** If two skills need the same file, each gets its own copy.

## Frontmatter

- Only the six fields the Agent Skills format allows: `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`. Most skills here use the first five. **Why:** some apps, including claude.ai, reject a skill with any other field. The full rules are in [`conventions.md` section 2](skill-authoring-workflow/references/conventions.md).
- `license: Apache-2.0`, matching the repo.
- `metadata` holds `author`, `ai-assistance` and a quoted `version` (`"0.1.0"`). A `category` and a quoted `updated` date (`"2026-12-12"`) are optional.
- **The description** says what the skill does, when to use it, and the words people actually say, and ends with a `Trigger terms:` line. **Why:** an agent decides whether to load a skill from its name and description alone. More in [`skill-structure.md` section 2](skill-authoring-workflow/references/skill-structure.md).

## How the instructions are laid out

- **Sections, in order:** When to use, When not to use, Terms, Parameters, Workflow, Follow-up questions, Common mistakes, References, Related skills.
- **A Parameters table** lists each input, how to get it, and what to do if you can't. **Why:** every value the agent needs has a source and a fallback, so it doesn't guess.
- **Every workflow step has Do, Check and If it fails.** As stated. **Why:** the way to recover from a problem sits next to the action that can cause it, and the agent knows when a step is done.
- **Each step names the reference file to read at that point,** and says what to do if the file can't be read. The References table at the end has a "Read at" column.
- **Plain language for a maintainer who isn't a developer:** short sentences, technical terms explained the first time, actions named rather than one agent's tools. See [`skill-structure.md` section 7](skill-authoring-workflow/references/skill-structure.md).

## How skills work with the person

- **Interviews:** questions are numbered and written out in the text, with a suggested default where there's a sensible one. A follow-up question isn't an answer. The agent never decides for the person silently, and open questions stay visible, by number, until they're answered. See [`interview.md`](skill-authoring-workflow/references/interview.md).
- **Outside guidance:** the agent says in its own words how it reads a guide, and the person confirms that reading before anything is built on it. See [`guidance-research.md`](skill-authoring-workflow/references/guidance-research.md).
- **Observed, not assumed:** facts about a repo, such as its default branch, come from the repo itself. Anything else is labeled as a guess or asked about.

## Describing the AI's role

- Each skill describes the AI's role in its `metadata.ai-assistance` line.
- The agent drafts the wording from what happened, asks the person, and leaves the placeholder `TODO, waiting for the author's wording` until they approve it. The wording says who did what, and doesn't imply that anyone reviewed or endorsed the skill unless they did.
- When a change touches a protected file, the agent says at delivery whether it touched the person's lines, so they can update the file's review marker. Only the person sets markers.

Details in [`attribution.md`](skill-authoring-workflow/references/attribution.md).

## Tests

- **Each skill has an `evals/` folder:** `evals.json` (behavior tests), `trigger-evals.json` (whether the skill loads when it should), a `README.md`, and fixtures in `files/`. Trigger tests that shouldn't load the skill are near-misses that share its keywords. Fixtures use made-up secret formats only.
- **Run the tests in a fresh setting,** more than once and in more than one agent if you can. **Why:** tests run in the conversation that wrote the skill are weak evidence, because that agent knows what the tests look for.

Details in [`evals.md`](skill-authoring-workflow/references/evals.md).

## Delivering a change

- **Changes come as a patch, with steps to apply it,** plus a `.skill` file and a ZIP of the skill folder. The patch is made on a branch off `main` and checked against a fresh clone.
- **Bump `metadata.version`:** minor for a change in behavior, patch for a wording fix. Update the matching tests in the same commit.
- **Protect the person's edits.** Markdown files outside the skill folders, every `SKILL.md` and every `evals/README.md` are protected, as is any file with a review marker, plus or minus what a root `CURATED_FILES.md` lists. The agent works from the latest `main`, reports commits made by hand since its last one, and shows each change to a protected file as a diff for approval before making it. **Why:** these files take a long time to review, and a broad rewrite loses the person's edits.
- **Commit trailers and review markers.** The agent's commits end with `AI-Assisted: <agent>`; add `Edited-by: <name>` if you change one before committing. A protected file can carry a hidden `<!-- human-review: edited|reviewed, <name>, YYYY-MM-DD -->` line, which only the person sets. A pull request that changes a protected file without updating its marker gets a reminder comment. **Why:** they record which changes were the agent's and which files the person has reviewed, so later updates keep the person's edits.
- **Planned work** goes in [`TODO/`](TODO/): one handoff file per task, saying what to do, what it depends on (including work in the other repo), what we know and how sure we are, and what to ask the author, with a README giving a suggested order. The pull request that finishes a task deletes its handoff. **Why:** a task can then be picked up by a new conversation or contributor without the history, in the right order, and the folder only ever shows open work.
- **Update the skill's entry** in [`skills_summary.md`](skills_summary.md), and its "Updated:" date.
- **Releases come in two kinds:**
  - **One skill,** tagged `<skill name>-v<version>`, for example `efficient-tool-builder-v0.3.0`. The version in the tag must match the skill's `metadata.version`. This is the usual kind: release a skill when it changes. Title the release with the skill's name and version (for example "efficient-tool-builder 0.3.0"), since GitHub's **Latest** label applies to the whole repo.
  - **Every skill,** tagged `all-<date>`, for example `all-2026-12-12` (add `.2`, `.3` and so on for another one on the same day). Each skill keeps its own version.
- **Publishing a release** runs [`.github/workflows/release-skills.yml`](.github/workflows/release-skills.yml). It first runs [`.github/scripts/check_skill_release.py`](.github/scripts/check_skill_release.py), which checks the tag and the frontmatter of each skill in the release against the conventions above: the allowed fields, `license`, the description and its `Trigger terms:` line, `author` and `ai-assistance` (with no TODO placeholders), and a quoted `version`. If anything needs fixing, the release stops with a list. Otherwise it builds a `.skill` file for each skill, leaving out `evals/`, and attaches them to the release. Run the same check before tagging, with the tag you plan to use: for example `python3 .github/scripts/check_skill_release.py efficient-tool-builder-v0.3.0` (needs PyYAML).

Details in [`delivery.md`](skill-authoring-workflow/references/delivery.md).

## Keeping this file and the skill in step

`skill-authoring-workflow` holds these conventions as defaults in its reference files, so it can help in other repos too. When it works on this repo, it compares this file with its references and reports any differences, without changing either. If you change a convention, change it in both places.

## Where these conventions come from

Several of these conventions are adapted from other people's work.

- **The [Agent Skills format](https://agentskills.io/specification),** originally developed by Anthropic and now an open standard: the folder with `SKILL.md`, the six frontmatter fields, `author` and a quoted `version` in `metadata`, keeping `SKILL.md` under about 500 lines, and keeping references one level deep.
- **Render's article [Your docs are now an API: writing for coding agents, not just humans](https://render.com/articles/your-docs-are-now-an-api-writing-for-coding-agents-not-just-humans#agent-skills-files-task-level-contracts),** and **Render's [skills repo](https://github.com/render-oss/skills):** the idea of a skill as a task-level contract, complete within its scope, with its parameters, ordering, verification and failure recovery in one self-contained artifact; one task per skill; the `license`, `compatibility` and `category` fields; the `Trigger terms:` line; the body section names; and naming the reference file inside the step that needs it; and saying so, then following a fallback, when a reference can't be retrieved.
- **Anthropic's [`skill-creator`](https://github.com/anthropics/skills/tree/main/skills/skill-creator) skill:** the `evals.json` and trigger-test formats, with their emphasis on near-misses; fixtures in `evals/files/`; descriptions written a little "pushy" so skills load when they should; starting with an interview, without asking for what the agent can find out itself; packaging as a `.skill` file; and the point that tests run by the agent that wrote the skill are less rigorous.

The rest is from smvgarcia: the Parameters table with a source and a fallback for every input; Do / Check / If it fails, with recovery inside each step; the "Read at" column; the interview rules; confirming how the agent reads outside guidance; the attribution practice; testing in fresh settings, with the weak-evidence caveat stated first; delivering a patch with apply steps; observing the default branch rather than assuming it; the `trigger-evals.json` and evals README layout; and writing throughout for maintainers who aren't developers.

*How this file was written: drafted with Claude under the direction of and with review by smvgarcia, who designed the conventions it describes.*
