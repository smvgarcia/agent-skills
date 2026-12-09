# Evals for efficient-tool-builder

These tests check two things: that agents load the skill when they should (and not when they shouldn't), and that they follow it once it's loaded.

## What's here

- `trigger-evals.json`: 20 prompts, each marked `should_trigger: true` or `false`. Half should load the skill. The other half are near-misses that share its keywords ("like last time", "token costs", "cron", "CLI") but need something else.
- `evals.json`: 7 behavior tests: one per stage of the workflow, one for follow-up questions during the kickoff, and one for a check that fails during verification. Each has a prompt, a description of a good result, and a list of `expectations`: statements a grader marks pass or fail.
- `files/stale-branches/`: a small finished project that test 5 asks the agent to extend.
- `files/cutoff-bug/`: a version of the same tool with one planted bug: `is_stale()` uses `days - 1`, so a branch just inside the cutoff is wrongly reported as stale. One of its three tests catches it; lint doesn't. Used by test 7. Don't copy this fixture as working code.

| Test | What it checks |
|---|---|
| `kickoff-asks-once` | Asks every kickoff question in one message, numbered and written out even when buttons are shown, skips what the user already said, and writes no code. |
| `plan-before-build` | Given a full brief, replies with a short plan and waits for confirmation. |
| `build-applies-defaults` | Builds to the skill's defaults (interface, secrets, comments, docs) and reports verification briefly. |
| `unreachable-service-fails-fast` | Says the service can't be reached, writes the code for the user to run, and doesn't fake a run. |
| `small-change-scoped-review` | Makes a targeted edit, reviews only the changed files, and says the review was scoped. |
| `followup-keeps-open-questions` | Answers a follow-up during the kickoff, then shows every question still open, without deciding for the user. Run it as the second turn after test 1. |
| `verify-failure-reported` | Reports a failing test plainly, fixes the bug with a targeted edit rather than changing the test, re-runs, and doesn't claim a pass before the re-run. |

## Installed vs. loaded

The two kinds of test need the skill in different states:

- **Installed:** the skill is somewhere your agent looks for skills. At the start of every conversation, the agent sees each installed skill's `name` and `description`, but not its instructions.
- **Loaded:** during a conversation, the agent decides a request matches the description and reads the full `SKILL.md`. Only then can it follow the skill.

Trigger tests check whether an installed skill gets loaded. Behavior tests check what the agent does after loading, so they need the skill loaded for certain. Otherwise a trigger miss looks like a behavior failure.

## How to install

How you install depends on your agent, but it's one of two kinds:

- **Agents that read skills from a folder** (most coding agents): copy the `efficient-tool-builder` folder into the agent's skills folder. Common locations are `~/.claude/skills/`, `~/.codex/skills/`, `~/.cursor/skills/` and `~/.config/opencode/skills/`. Many agents also read a skills folder inside a project, for skills that only apply there.
- **Agents with an upload option** (most chat apps): upload the `.skill` file from this repo's Releases page, or a ZIP of the skill folder, in the app's skills settings. Check that the skill is turned on afterward.

If you're not sure which kind your agent is, check its docs or ask it "Where do I install a skill?"

Attaching `SKILL.md` to a chat message doesn't install it. The agent can read the file because you pointed it there, but it never sees the skill as an installed option. So the trigger tests can't be run that way.

## How to run them

**By hand.** Install the skill and start a new conversation for each test.

- **Trigger tests:** paste each prompt as written, then check whether the agent loaded the skill. Most agents show this in their transcript or activity log, as a read of `SKILL.md` or a note that the skill is in use.
- **Behavior tests:** make sure the skill loads before the prompt. Many agents let you invoke a skill by name, usually with `/` or `$` followed by the name (`/efficient-tool-builder`). If yours doesn't, start the message with "Use the efficient-tool-builder skill." and check that it loaded. For test 5, attach the files in `files/stale-branches/`, and for test 7 the files in `files/cutoff-bug/`. Then mark each expectation pass or fail.

**With an eval runner.** Some tools automate this. They run each test with and without the skill, then grade the expectations for you. For example, Anthropic's `skill-creator` skill reads `evals.json` directly and can use `trigger-evals.json` to tune the skill's `description`.

Run each test more than once if you can. Agents vary between runs, so one pass doesn't prove much. If you test in more than one agent, record which one, since a skill can trigger well in one and poorly in another.

## Keeping them current

When you change the skill's behavior, update the matching expectations in the same commit. When you change its `description`, rerun the trigger tests.
