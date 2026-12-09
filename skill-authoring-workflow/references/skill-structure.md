# Skill structure

Read this at steps 5 and 6. It describes the task-contract structure: `SKILL.md` sets the inputs, the order of the work, how to check each step and what to do when a step fails, and names the reference file to read at each step. Reference files hold the detail. Together, the folder is one package with everything the agent needs to finish the task.

Follow the target repo's conventions (step 2) where they differ from this file, except for the format rules in `conventions.md` section 2.

## Contents

1. The folder
2. Writing the description
3. `SKILL.md` sections
4. Workflow steps
5. Reference files
6. Scripts
7. Writing style
8. `SKILL.md` template

## 1. The folder

```
<skill-name>/
├── SKILL.md            # the contract: inputs, steps, checks, failure handling
├── references/         # detail each step reads at a named point
├── scripts/            # optional: tools the agent runs
├── assets/             # optional: templates or files used in the output
└── evals/              # tests (left out of packaged .skill files, if the repo does that)
```

- Everything a step needs is in the folder. Don't make a step depend on another skill or a website to finish. If several skills need the same reference, copy it into each.
- Reference files are one level deep: `SKILL.md` points to them, and they don't send the agent on to further files to finish a step.

## 2. Writing the description

The description is the only part an agent reads before deciding to load the skill. Write it in the third person, in this order:

1. What the skill does, in one sentence ("Reviews the security of a small tool…").
2. What it produces or how it works, in one or two sentences.
3. When to use it, including the words users actually say ("Use this whenever someone asks for…, especially if they mention…").
4. If the repo does this, a "Trigger terms:" line.

Make it a little insistent: agents tend to under-use skills. Stay under 1024 characters, with no angle brackets. Check it against the trigger tests' near-misses: would those requests wrongly match?

## 3. `SKILL.md` sections

In this order, adapting names to the repo's conventions:

1. **Title and one-paragraph summary:** what the skill does and what it produces.
2. **How this skill is organised** (one or two sentences): `SKILL.md` sets the order; each step names the file to read.
3. **When to use** and **When not to use:** concrete situations, including near-misses and what to do instead.
4. **Terms used in this skill:** words with a specific meaning here, used the same way everywhere. Agents treat two words for one thing as two things.
5. **Parameters:** a table of every input, how to get it, and what to do if you can't.
6. **Workflow:** numbered steps (section 4).
7. **Follow-up questions:** how to handle common questions after the main task.
8. **Common mistakes:** one line each.
9. **References:** a table: document, the step that reads it, what it contains.
10. **Related skills:** names and when to use them instead.

## 4. Workflow steps

Each step has the same parts:

- **Do:** imperative instructions, numbered if order matters. Start with "Read `references/<file>.md`" when the step needs a reference.
- **Check:** how the agent knows the step is done, something it can observe ("the validator prints Valid skill").
- **If it fails:** each likely failure and what to do. Include "if the reference file can't be read": give a short fallback in `SKILL.md`, and say to tell the user the detail wasn't available.

Keep explanation out of the Do lists. If a step needs a reason, put it in one sentence before **Do:**. Mixing background into instructions makes agents misread background as steps, or skip steps as background.

Order steps so that decisions come before work that depends on them: interview, research, plan and confirmation before drafting; tests before delivery.

## 5. Reference files

Each reference file starts with:

1. A title.
2. "Read this at step N" and one or two sentences on what it's for.
3. A numbered **Contents** list, for files over about 40 lines.

Then sections matching the contents. Good reference material: checklists, tables (situation → action), templates, worked examples, commands by language or platform, failure tables. Avoid repeating what `SKILL.md` says; point back to the step instead.

## 6. Scripts

- Use scripts for checks or transformations that should give the same result every time (scanning, validating, packaging).
- Say at the top what the script does, whether it changes anything, its dependencies, and how to run it.
- Make it safe by default: read-only unless the step is about writing, and never print secrets.
- Test it on real inputs before delivering it, including one that should fail.
- In `SKILL.md`, say what to do if the script can't run (no shell, missing dependency).

## 7. Writing style

- Match the target repo's existing skills, and write for the user audience from the interview.
- Short sentences. One instruction per sentence where possible.
- Use the same word for the same thing throughout, in every file.
- Explain each technical term the first time it appears, in a few words.
- Prefer "do X" to "you should consider X". Explain why in a sentence when the reason isn't obvious; don't stack MUSTs.
- Name actions, not one agent's tools ("present the file", not a specific tool's name), so the skill works across agents.

## 8. `SKILL.md` template

```markdown
---
name: <skill-name>
description: >-
  <What it does.> <What it produces.> Use this whenever <situations and the
  words users say>.
  Trigger terms: <terms, if the repo uses this line>.
license: <repo's license>
compatibility: <only if needed>
metadata:
  author: <author>
  ai-assistance: TODO, waiting for the author's wording
  version: "0.1.0"
  category: <category>
---

# <Title>

<One paragraph: what it does and produces.>

This file sets the order of the work. Each step names the file in `references/` to read at that point. Everything needed is in this skill's folder.

## When to use
- ...

## When not to use
- ...

## Terms used in this skill
- **<Term>:** ...

## Parameters

| Parameter | How to get it | If you can't |
|---|---|---|
| `<NAME>` | ... | ... |

## Workflow

### Step 1: <name>

**Do:**
1. Read `references/<file>.md`.
2. ...

**Check:** ...

**If it fails:**
- ...

## Follow-up questions
...

## Common mistakes
- ...

## References

| Document | Read at | Contents |
|---|---|---|
| `references/<file>.md` | Step 1 | ... |

## Related skills
- **<skill>:** ...
```
