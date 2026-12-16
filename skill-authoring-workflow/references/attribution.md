# Describing the AI's role

Read this at step 8. Only the author knows who did what, so the agent drafts the wording from what happened in the conversation, shows it, and asks. Nothing describing the AI's role is final until the author approves it.

## Contents

1. Where attribution appears
2. The placeholder
3. What to ask
4. Rules for the wording
5. Draft wording
6. Remind the author about the review markers

## 1. Where attribution appears

Check the target repo's existing skills and docs (step 2) for where they describe AI involvement. Common places:

- An `ai-assistance` key (or similar) in the skill's `metadata`.
- The repo's catalog or summary file entry for the skill.
- A README "how this was built" section.

Use the same place and style the repo already uses. If the repo has no convention, ask whether the author wants one, and suggest the `metadata` key.

## 2. The placeholder

Until the author answers, write a clearly marked placeholder instead of a guess:

```yaml
metadata:
  ai-assistance: TODO, waiting for the author's wording
```

Use the same `TODO, waiting for the author's wording` text in any catalog entry or README sentence that describes the AI's role. `scripts/check_skill.py` reports any `TODO` left in the skill, so it can't be delivered by accident without the author seeing it.

If the author says they don't want an attribution line in this skill, leave the key out entirely rather than leaving the placeholder.

## 3. What to ask

Add this to the open questions (see `interview.md` section 2), with a draft from section 5 filled in from what happened:

> How would you like to describe the AI's role in this skill? Here's a draft based on our conversation: "*draft*". Tell me what's wrong or missing, especially which parts you designed, directed, wrote or edited yourself. Until you answer, the skill has a placeholder, and I won't fill it in myself.

If any of these aren't clear from the conversation, ask them alongside the draft, no more than two at once:

- Which parts did the author design or decide (the workflow, the structure, the rules)?
- Did the author write or edit any of the text, or review all of it?
- Is anyone else involved (a team, a co-author)? Mention them only if confirmed.

## 4. Rules for the wording

1. **Say who did what.** Which parts an AI drafted, and which the author designed, directed, wrote, edited or reviewed.
2. **Name the AI tool** if the author is comfortable with that.
3. **Don't overstate review or testing.** "Tested in a fresh setting" only if the author did; tests the AI ran in the same conversation aren't independent.
4. **No borrowed authority.** Don't imply a team, employer or organization reviewed or endorses the skill unless the author confirms it.
5. **Keep it short** in `metadata`: one line. Fuller descriptions go in the README if the author wants them.
6. **Match the repo's existing lines** in tone and structure, if there are any.

## 5. Draft wording

Adapt these; don't paste them unchanged.

- **The author designed it and edited the text:** "Drafted with *AI tool*; designed, directed and edited by *author*"
- **The author directed it and reviewed the text:** "Drafted with *AI tool* under the direction of *author*, who reviewed all text"
- **The author directed it but hasn't reviewed everything:** "Drafted with *AI tool* under the direction of *author*"
- **Mostly the author's own writing:** "Written by *author*, with editing help from *AI tool*"
- **For a skill that will keep being updated:** "Drafted with *AI tool* under the direction of *author*, who reviews and approves every change, with edits as appropriate". This stays true across updates, so it doesn't need changing each time; the commit trailers and review markers record each update (`protected-files.md` sections 9 and 10).

## 6. Remind the author about the review markers

When a delivered change touches a protected file (`protected-files.md` section 1), add a reminder at delivery, in the list of what stays manual (`SKILL.md` step 11), one line per file, saying whether the change touched the author's lines (`protected-files.md` section 3):

> `README.md`: this patch changes 4 lines, none of them yours. Your edits are intact, so keep `edited`. If you review the changes, update the date.

> `CONTRIBUTING.md`: this patch changes 2 lines you edited (in `0b83ae7`). Check those before approving. Keep `edited` either way.

If a protected file has no marker, say so and suggest one. Never add, change or remove a marker yourself; only the author sets it (`protected-files.md` section 10).
