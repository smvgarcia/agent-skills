# Handoff: reword the attribution lines in agent-skills

Written 2026-12-18. Start a new conversation with this file; `smvgarcia/agent-skills` is public, so a clone is enough. This repo's half of a change in two repos; the other half is [`TODO/attribution-wording.md` in uc-cdis/gen3-agent-skills](https://github.com/uc-cdis/gen3-agent-skills/blob/main/TODO/attribution-wording.md).

## The task

Reword each skill's `metadata.ai-assistance` line, and each "How this file was written" footer, so they stay true across future updates. The agreed wording ends with "…who reviews and approves every change, with edits as appropriate." Each change is a protected-file diff for the author to approve, as a pull request of its own.

## Depends on

Nothing.

## Where the changes probably go

As of 2026-12-18:

- **`skill-authoring-workflow/SKILL.md`:** "Drafted with Claude; designed, directed and edited by smvgarcia"
- **`ai-tool-security-review/SKILL.md`:** "Drafted with Claude; designed, directed and edited by smvgarcia"
- **`efficient-tool-builder/SKILL.md`:** "Drafted with Claude; designed, directed and reviewed by smvgarcia"
- **`CONTRIBUTING.md`, the last line:** "How this file was written: drafted with Claude under the direction of and with review by smvgarcia, who designed the conventions it describes."

A wording change in a `SKILL.md` is a patch-level version bump for that skill, by this repo's rule.

## What we know, and how sure we are

From the repo, checked 2026-12-18: these are the only attribution lines and footers outside the reference files and tests. `skill-authoring-workflow/references/attribution.md` section 5 holds the future-proof draft.

## Open questions for the author

1. Keep "designed" in the lines that have it? It says something the closing clause doesn't.

## Not part of this task

The review markers themselves, which only the author sets.
