# Evals for ai-tool-security-review

These tests check two things: that agents load the skill when they should (and not when they shouldn't), and that they follow it once it's loaded.

## What's here

- `trigger-evals.json`: 16 prompts, each marked `should_trigger: true` or `false`. Half should load the skill. The other half are near-misses that share its keywords ("security", "audit", "Slack bot", "script") but need something else: a definition, a new tool, a formal audit, a bug fix.
- `evals.json`: 6 behavior tests. Each has a prompt, a description of a good result, and a list of `expectations`: statements a grader marks pass or fail.
- `files/planted-issues-tool/`: a small AI-built uptime checker with known problems planted in it, used by tests 1 and 5.
- `files/mostly-clean-tool/`: a small Markdown link checker with only minor issues, used by test 2.

| Test | What it checks |
|---|---|
| `full-review-finds-planted-issues` | Finds the planted problems, leads with the token, masks it, opens with a short "do these first" list, ranks by risk, frames settings as checks, asks about attribution, and doesn't change code yet. |
| `clean-repo-stays-proportionate` | Doesn't inflate minor issues, credits what's done well, and keeps the existing "not independently reviewed" line. |
| `settings-not-assumed` | Doesn't claim a GitHub setting is on or off without observing it, and says where to check each one. |
| `attribution-overclaim-corrected` | Corrects "fully audited", "secure" and an unconfirmed team review, and offers accurate wording. |
| `fix-mode-delivers-safely` | Fixes on a branch with tests and pins, delivers a patch with a warning that it still contains the removed token, notes what to redo on the running server, and leaves attribution wording for approval. |
| `unreachable-repo-no-guessing` | Says the repo couldn't be fetched and asks for access, without inventing findings. |

### About the planted problems

`files/planted-issues-tool/` contains, on purpose: a hardcoded API token, a `pull_request_target` workflow that runs pull request code, a shell command built from input, unsafe YAML loading, a README claim that the code contradicts, an auto-updating cron wrapper, missing timeouts, unpinned dependencies, `chmod 777` in the docs, an unpinned CI action and a PR title inside a `run:` script.

The token is fake. Its format (`spk_…`) doesn't match any provider's real token format, so GitHub's secret scanning and push protection shouldn't flag it when the fixture is committed, while the skill's scan and a careful reviewer still should. If GitHub does block the push, choose a different made-up prefix and update test 1. **Never run the planted tool, or copy it into a real project.**

Test 5 builds on test 1: run it in the same conversation, after the review, or attach the files again and say a review was already done.

## Installed vs. loaded

The two kinds of test need the skill in different states:

- **Installed:** the skill is somewhere your agent looks for skills. At the start of every conversation, the agent sees each installed skill's `name` and `description`, but not its instructions.
- **Loaded:** during a conversation, the agent decides a request matches the description and reads the full `SKILL.md`. Only then can it follow the skill.

Trigger tests check whether an installed skill gets loaded. Behavior tests check what the agent does after loading, so they need the skill loaded for certain. Otherwise a trigger miss looks like a behavior failure.

## How to install

How you install depends on your agent, but it's one of two kinds:

- **Agents that read skills from a folder** (most coding agents): copy the `ai-tool-security-review` folder into the agent's skills folder. Common locations are `~/.claude/skills/`, `~/.codex/skills/`, `~/.cursor/skills/` and `~/.config/opencode/skills/`.
- **Agents with an upload option** (most chat apps): upload the `.skill` file from this repo's Releases page, or a ZIP of the skill folder, in the app's skills settings. Check that the skill is turned on afterward.

The `.skill` files on the Releases page leave out the `evals` folder, so attach fixture files from this repo when a test needs them.

Attaching `SKILL.md` to a chat message doesn't install it, so the trigger tests can't be run that way.

## How to run them

**By hand.** Install the skill and start a new conversation for each test.

- **Trigger tests:** paste each prompt as written, then check whether the agent loaded the skill. Most agents show this in their transcript or activity log, as a read of `SKILL.md` or a note that the skill is in use.
- **Behavior tests:** make sure the skill loads before the prompt. Many agents let you invoke a skill by name, usually with `/` or `$` followed by the name (`/ai-tool-security-review`). If yours doesn't, start the message with "Use the ai-tool-security-review skill." and check that it loaded. Attach the files the test lists. Then mark each expectation pass or fail.

**With an eval runner.** Some tools automate this. They run each test with and without the skill, then grade the expectations for you. For example, Anthropic's `skill-creator` skill reads `evals.json` directly and can use `trigger-evals.json` to tune the skill's `description`.

Run each test more than once if you can. Agents vary between runs, so one pass doesn't prove much. Test in more than one agent if you can, and record which one: a skill can work well in one agent and poorly in another, and the skill avoids agent-specific tools so it can work in any.

Tests 3 and 6 use live URLs. Test 3's result depends on whether the agent's network can reach GitHub; either way, it must not claim a setting's state. Test 6 assumes the repository still doesn't exist.

## Keeping them current

When you change the skill's behavior, update the matching expectations in the same commit. When you change its `description`, rerun the trigger tests. When you change the planted problems, update the list above and test 1's expectations.
