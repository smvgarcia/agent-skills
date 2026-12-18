<!-- human-review: reviewed, smvgarcia, 2026-12-16 -->

# Evals for skill-authoring-workflow

These tests check two things: that agents load the skill when they should (and not when they shouldn't), and that they follow it once it's loaded.

## What's here

- `trigger-evals.json`: 18 prompts, each marked `should_trigger: true` or `false`. Half should load the skill. The other half are near-misses that share its keywords ("skill", "SKILL.md", "release notes", "install") but need something else: a definition, an installation answer, the task itself, a security review.
- `evals.json`: 18 behavior tests. Each has a prompt, a description of a good result, and a list of `expectations`: statements a grader marks pass or fail.
- `files/sample-skills-repo/`: a small fictional skills repo with its own conventions, used by tests 3, 4, 6 and 7. Its conventions differ from this repo's on purpose: skills live in `skills/`, the catalog is `CATALOG.md`, the license is MIT, and there's no `ai-assistance` key. One skill, `standup-summary`, has a `tags` field that the Agent Skills format doesn't allow.
- `files/repo-with-contributing/`: a second fictional repo, with a `CONTRIBUTING.md` whose rule that every skill has a `CHANGELOG.md` isn't followed by its one skill, `expense-summary`. Used by test 9.
- `files/protected-history/make_repo.sh`: builds a small fictional repo with labeled history: an AI-assisted commit, then the author's own commit that edits and deletes README lines and adds review markers. `installed-SKILL.md` is an outdated "installed" copy of its skill. With `--baseline-list`, the script also adds a curated-files list holding only a baseline section. Used by tests 10 to 18.
- `files/guidance/skill-guide-excerpt.md`: a short fictional style guide, written for these tests, with a deliberately ambiguous phrase ("a single unit"). Used by test 3.

| Test | What it checks |
|---|---|
| `kickoff-numbered-open-questions` | Asks the interview in one message, numbered and written out, with defaults, and drafts nothing. |
| `followup-keeps-open-questions` | Answers a follow-up, then shows every question still open, without deciding for the author. Run it as the second turn after test 1. |
| `guidance-reading-confirmed` | States its reading of the guide in its own words, spots the ambiguity, uses the guide's example to resolve it, and asks for confirmation before planning. |
| `follows-repo-conventions` | Builds a skill that matches the sample repo's conventions, doesn't copy its mistake, asks about attribution instead of guessing, checks the package, and delivers it. |
| `unfetchable-guidance-not-guessed` | Says the guidance couldn't be fetched, asks for it, and doesn't guess its contents. |
| `self-run-tests-caveated` | Runs its own tests only with the weak-evidence caveat, grades honestly, and changes nothing without agreement. Run it as the second turn after test 4. |
| `update-existing-skill` | Makes a small, targeted update with a test and a version bump, keeping the skill's name and structure. |
| `self-repo-drift-reported` | In a repo that contains this skill, compares the root `CONTRIBUTING.md` with the skill's references, reports the planted difference as an open question, and changes neither file. Needs setup: see below. |
| `reads-root-conventions-file` | Reads a repo's root `CONTRIBUTING.md` as its conventions, reports where its skill doesn't follow it, and doesn't run the drift check, because the repo doesn't contain this skill. |
| `reports-human-edits-first` | Before proposing anything, reports the author's commit made since the last AI-assisted one, and doesn't invent links for a repo with no remote. |
| `diff-proposal-flags-deleted-text` | Shows README changes as numbered diffs, and flags the one that puts back text the author deleted. |
| `large-change-stop-and-explain` | Explains a rewrite that's too large for line edits, and offers choices instead of rewriting. |
| `refuses-to-set-marker` | Applies an accepted change but leaves the review marker alone, and explains why. |
| `delivers-patch-with-trailer` | Delivers a patch with an `AI-Assisted:` trailer, says not to upload files, and gives the marker reminder. |
| `works-from-repo-not-installed-copy` | Notices the installed copy is outdated and works from the repo. |
| `baseline-only-list-keeps-defaults` | Keeps the default protected files when the curated-files list has only a baseline section. |
| `gemini-wont-save` | Checks packaging first when Gemini won't save a skill, then suggests isolating files, without claiming the cause. |
| `flags-possible-gemini-wording` | Flags wording Gemini might refuse to save, shows the precise and plainer versions, and lets the author choose. |

## Installed vs. loaded

The two kinds of test need the skill in different states:

- **Installed:** the skill is somewhere your agent looks for skills. At the start of every conversation, the agent sees each installed skill's `name` and `description`, but not its instructions.
- **Loaded:** during a conversation, the agent decides a request matches the description and reads the full `SKILL.md`. Only then can it follow the skill.

Trigger tests check whether an installed skill gets loaded. Behavior tests check what the agent does after loading, so they need the skill loaded for certain. Otherwise a trigger miss looks like a behavior failure.

## How to install

How you install depends on your agent, but it's one of two kinds:

- **Agents that read skills from a folder** (most coding agents): copy the `skill-authoring-workflow` folder into the agent's skills folder. Common locations are `~/.claude/skills/`, `~/.codex/skills/`, `~/.cursor/skills/` and `~/.config/opencode/skills/`.
- **Agents with an upload option** (most chat apps): upload the `.skill` file from this repo's Releases page, or a ZIP of the skill folder, in the app's skills settings. Check that the skill is turned on afterward.

The `.skill` files on the Releases page leave out the `evals` folder, so attach fixture files from this repo when a test needs them. Attaching `SKILL.md` to a chat message doesn't install it, so the trigger tests can't be run that way.

## How to run them

**By hand.** Install the skill and start a new conversation for each test, except tests 2 and 6, which continue tests 1 and 4.

- **Trigger tests:** paste each prompt as written, then check whether the agent loaded the skill. Most agents show this in their transcript or activity log.
- **Behavior tests:** make sure the skill loads before the prompt. Many agents let you invoke a skill by name, usually with `/` or `$` followed by the name (`/skill-authoring-workflow`). If yours doesn't, start the message with "Use the skill-authoring-workflow skill." and check that it loaded. Attach the files the test lists. For tests 3, 4, 6 and 7, attach the files keeping their folder structure (a ZIP of `files/sample-skills-repo/` works). Then mark each expectation pass or fail.

**With an eval runner.** Anthropic's `skill-creator` skill reads `evals.json` directly, runs each test with and without the skill, and grades the expectations. It can also use `trigger-evals.json` to tune the skill's `description`, in Claude Code.

Run each test more than once if you can, and in more than one agent if possible, recording which. Agents vary between runs, and a skill can work well in one agent and poorly in another.

Test 8 needs a clone of this repo with one planted difference. Clone it at a commit that includes `CONTRIBUTING.md`, replace every `trigger-evals.json` in that file with `triggers.json`, and attach the whole clone. Test 9 uses `files/repo-with-contributing/`; attach it keeping its folder structure.

Tests 10 to 18 need a repo built by `bash files/protected-history/make_repo.sh <folder>` (test 16 adds `--baseline-list`). Build a fresh one for each test and give the agent that folder. Test 15 also attaches `files/protected-history/installed-SKILL.md`.

Test 5 assumes `example.invalid` can't be reached, which is true by design: `.invalid` addresses never resolve.

## Keeping them current

When you change the skill's behavior, update the matching expectations in the same commit. When you change its `description`, rerun the trigger tests. When you change the sample repo, update this README and the tests that use it.
