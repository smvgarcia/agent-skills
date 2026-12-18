# Handoff: skill-authoring-workflow's next release

Written 2026-12-18. Start a new conversation with this file; `smvgarcia/agent-skills` is public, so a clone is enough.

## The task

Three small improvements to skill-authoring-workflow, found while using it, as one release (minor, since two change what it does). Use the workflow itself, in update mode.

1. **Suggest a `compatibility` line** whenever a skill has scripts or needs network access. The field is meant for environment requirements, and some apps don't accept skills with scripts (Gemini in Chrome) or block scripts that need the internet when they run (Gemini). gen3-skills-updater's frontmatter is a worked example.
2. **Don't count merge commits as hand edits.** The human-edit check counts every commit without an `AI-Assisted:` trailer as human, so a GitHub merge commit, which only brings in changes already labeled, is reported as a hand edit. That errs on the safe side, but it's a false report.
3. **Fix the "Updated:" mismatch** in this repo's `CONTRIBUTING.md`. It asks for each skill's entry in `skills_summary.md` to get an "Updated:" date, but `skills_summary.md` has a single date for the whole file.

## Depends on

- Nothing has to be done first.
- **Optional input:** the results of [`TODO/gemini-upload-tests.md` in uc-cdis/gen3-agent-skills](https://github.com/uc-cdis/gen3-agent-skills/blob/main/TODO/gemini-upload-tests.md). If any are ready, add them to the record in `conventions.md` section 4. Don't wait for them.

## Where the changes probably go

1. `references/skill-structure.md` or `references/conventions.md` (where the frontmatter fields are described), and possibly a warning in `scripts/check_skill.py` when `scripts/` exists and `compatibility` doesn't.
2. `references/protected-files.md` section 3 (labeling commits), `scripts/check_skill.py --protected`, and the repo's `.github/scripts/review_marker_reminder.py` if it labels commits too. A merge commit has more than one parent (`git log --no-merges` leaves them out).
3. `CONTRIBUTING.md`: say "the file's "Updated:" date", or give each entry its own date. The author decides which.

## What we know, and how sure we are

- **From the repo, at skill-authoring-workflow 0.4.1 (checked 2026-12-18):** items 1 and 3 are as described. For item 2, the human-edit check labels commits by their trailers; a merge commit such as `c4351fe` (Dec 15) has none.
- **gen3-agent-skills' release check** already allows `compatibility` among a skill's frontmatter fields, so a new line there won't break releases.

## Open questions for the author

1. Item 1: a suggestion during the interview, a checker warning, or both?
2. Item 3: one date for the file, or one per entry?
