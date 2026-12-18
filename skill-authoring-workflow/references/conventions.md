# Repo conventions and the Agent Skills format

Read this at step 2. A new skill should look like it belongs in its repo, and must follow the Agent Skills format so it loads in any compatible agent. Detect the repo's conventions from its files; don't assume them.

## Contents

1. Detecting the target repo's conventions
2. The Agent Skills format: hard rules
3. Naming
4. Agent-specific limits
5. When the repo's conventions and the format disagree
6. Conventions summary template
7. When the target repo contains this skill

## 1. Detecting the target repo's conventions

Clone or open the repo, then check each item. Record what you **observed**; write "not found" rather than guessing.

| Item | How to find it |
|---|---|
| Conventions file | A file at the repo root that states the repo's conventions: `CONTRIBUTING.md`, `CONVENTIONS.md`, or a "Contributing" section in the README. Only the root counts: a `references/conventions.md` inside a skill, including this one, is that skill's instructions, not the repo's conventions. Read it in full. It says what the author intends, so record what it says. Where the existing skills do something different, list the difference for the author rather than choosing. |
| Default branch | `git remote show origin`, or `git symbolic-ref refs/remotes/origin/HEAD` |
| Where skills live | Top-level folders with a `SKILL.md`, or a `skills/` folder. `find . -name SKILL.md -not -path './.git/*'` |
| Frontmatter fields used | Read every existing `SKILL.md`. Note which optional fields appear (`license`, `compatibility`, `metadata`, `allowed-tools`) and how the `description` is written (one line, or a folded `>-` block; a "Trigger terms:" line or not). |
| `metadata` keys | For example `author`, `version`, `category`, `ai-assistance`. Note each key's style (quoted versions, author handle). |
| Body structure | Section names and order across existing skills: "When to use", workflow steps, "References", "Related skills", "Common mistakes". |
| References style | Do steps name the file to read at that point? Is there a References table or list? Are shared files copied into each skill? |
| Scripts | Language, how they're invoked from `SKILL.md`, whether they're executable. |
| Evals | Folder name, file names (`evals.json`, `trigger-evals.json`, case folders), the fields each test uses, an `evals/README.md`, fixture folders. |
| Catalog or summary file | For example `skills_summary.md`, `README.md` tables, `CATALOG.md`. Note the entry format and any "Updated:" date. |
| Release or packaging | `.github/workflows/` that build `.skill` files; what they include and exclude; checks (such as `name` matching the folder). |
| License | The repo's `LICENSE`, and the `license` field in existing skills. |
| Writing style | Sentence length, use of bold lead phrases, second person or imperative, how jargon is explained. |

If the repo has no skills yet, use the Agent Skills format (section 2) with the minimum structure from `skill-structure.md`, and say there were no conventions to follow.

## 2. The Agent Skills format: hard rules

These come from the Agent Skills specification. A skill that breaks them may fail to load.

- **Folder:** one folder per skill, containing `SKILL.md`. Optional subfolders: `scripts/`, `references/`, `assets/`. Anything else is allowed.
- **Frontmatter:** YAML between two `---` lines at the very start of `SKILL.md`.
- **Allowed frontmatter fields, and only these:** `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`. Any other key fails validation, and some apps (including claude.ai) reject the skill.
- **`name`:** required; 1 to 64 characters; lowercase letters, digits and hyphens only; no leading, trailing or double hyphens; must match the folder name.
- **`description`:** required; 1 to 1024 characters; says what the skill does and when to use it. No angle brackets (`<`, `>`) anywhere in the frontmatter.
- **`compatibility`:** optional; up to 500 characters; environment needs (tools, network, products). Most skills don't need it.
- **`metadata`:** optional; a map of string keys to **string** values. Quote versions (`version: "0.1.0"`).
- **`allowed-tools`:** optional and experimental; support varies by agent. Leave it out unless the author asks.
- **Size:** keep `SKILL.md` under about 500 lines (about 5,000 tokens). The whole body loads when the skill activates; move detail into reference files.
- **References:** link them with relative paths from the skill folder (`references/checklist.md`), and keep them one level deep: a reference file shouldn't send the agent to another reference file to finish a step.

The validator from the specification checks most of these: `pip install skills-ref`, then `agentskills validate <skill-folder>`. `scripts/check_skill.py` checks these and the repo-specific items too.

## 3. Naming

- Describe the task, not the tool: `ai-tool-security-review`, not `security-helper`.
- Check for clashes: search the target repo, and avoid names close to well-known published skills. For example, Anthropic's public skills include `skill-creator`, `mcp-builder` and `web-artifacts-builder`, so avoid "creator", "builder" and close synonyms for a skill about making skills.
- Offer the author two or three options with a one-line reason each, and let them choose.

## 4. Agent-specific limits

Some apps add rules on top of the format. The ones known to matter:

- **Claude apps:** `name` and `description` can't contain XML tags, and `name` can't contain "anthropic" or "claude". Write the `description` in the third person ("Reviews a repository…", not "I can review…").
- **All agents:** an agent decides to load a skill from its `name` and `description` alone. Put what the skill does, when to use it, and the words users actually say in the description.
- Don't rely on one agent's tools by name (for example a specific file-presenting tool). Describe the action ("present the file to the user") so the skill works elsewhere.
- **Gemini (gemini.google.com):** Google's help says Gemini doesn't accept `.skill` files and needs `SKILL.md` at the top of the upload, not inside a folder. In a test on 2026-12-17, though, a `.skill` file with `SKILL.md` inside a folder uploaded fine, so these rules may have changed or may vary. If an upload fails, try a zip with `SKILL.md` at the top. Leave out hidden and binary files (`.DS_Store`, `__MACOSX/`, `__pycache__/`, `.pyc`). Google's help also says an upload fails over 100 MB, with a `SKILL.md` over 10 MB, or with more than 100 files, and that scripts that need the internet are blocked when the skill runs. `package_skill.sh --gemini` builds a zip with `SKILL.md` at the top and those files left out (`delivery.md` section 4). Sources: [Create and manage skills](https://support.google.com/gemini/answer/17094296), [Transfer skills from other platforms](https://support.google.com/gemini/answer/18977944).
- **Gemini in Chrome:** instructions and reference files only. A skill with script files such as `.py` or `.js` can't be uploaded, and fields such as `license` are removed on import. Source: [Build and import agent skills in Gemini in Chrome](https://developer.chrome.com/blog/skills-in-gemini-in-chrome).

### Gemini's content check

As far as we know, this only affects Gemini. In upload tests on 2026-12-17, Gemini refused to save a skill because of the wording of one passage, with the error "Sorry, we can't save your skill." The error named no file and no cause. Google's pages don't describe this check; everything here comes from that one round of tests.

What we saw:

- **Rejected:** a passage naming a security header and the value it was changed to so a page could be shown in another site's frame, and saying a fix stopped redirects the browser blocks as mixed content. The same facts in plain words ("changes the framing header so the page can be shown inside the portal's own pages") saved. We didn't find out which of the two sentences was the trigger.
- **Saved:** a section about reflected CORS origins, and cookies being stripped to get past CSRF checks; a configuration that turns authentication off; `curl` commands with a bearer token. Also, in a later upload the same day, this skill itself, including the example below with the exact header name and value and the general description of the rejected passage above. So the check doesn't reject every mention of security, and naming the header and its new value wasn't enough on its own; the trigger may have been the sentence about mixed content, or the surrounding text. It seems to react to text that reads like instructions for getting around a browser protection, but that's a guess from one case.

**Review the wording.** While drafting, and again at step 9, read new and changed text for passages that read like instructions for weakening or getting around a browser or security control (framing or content-security headers, mixed content, switching a check off). Don't reopen unchanged text unless the author asks for a whole-skill review. If nothing looks risky, say nothing. For each passage that does, show both versions and let the author choose:

> **Possible Gemini upload risk, `references/workspaces.md`:**
> - **Precise:** "replaces the app's `X-Frame-Options: DENY` with `SAMEORIGIN` so it loads in the portal's iframe"
> - **Plainer:** "changes the app's framing header so it can be shown inside the portal's own pages"
>
> The precise version is better for people using the skill, since it has the exact terms they'll search for. But wording like this has triggered Gemini's content check once before, which gives only a general error ("Sorry, we can't save your skill"). As far as we know, this only matters if you'll upload the skill to Gemini. Would you rather keep the precise wording and risk coming back to adjust it if an upload fails, or use the plainer wording now?

If the author says the skill won't go to Gemini, stop flagging for the rest of the conversation. If they keep the precise wording and an upload then saves, add the case to "Saved" above, so the same kind of passage isn't flagged again; if it fails, add it to "Rejected".

**When an upload fails** with "Sorry, we can't save your skill": first check the packaging against the Gemini entry above. If that's right, upload `SKILL.md` with one reference file at a time, then split the failing file by section, then by paragraph. Don't guess the cause before that.

## 5. When the repo's conventions and the format disagree

The format wins for anything that affects loading (section 2). For everything else, the repo's conventions win. If an existing skill in the repo breaks a hard rule, don't copy the mistake: follow the rule and tell the author which skill has the problem.

## 6. Conventions summary template

Write this down before planning (step 4), and include it in the plan so the author can correct it:

```
Target repo: <url or path>   Default branch: <observed name>
Skills live in: <top-level folders | skills/>
Frontmatter: name, description (<style>), license (<value>), compatibility (<used?>), metadata keys: <list>
Body sections: <order>
References: <step-anchored? table? shared files copied?>
Evals: <folder, files, fields, README?, fixtures?>
Conventions file: <path | not found>; differences from the skills: <list | none>
Catalog/summary: <file, entry format, date line?>
Release: <workflow? includes/excludes>
Not found: <items>
```

## 7. When the target repo contains this skill

The target repo may be the one this skill is kept in, or a fork of it. Then the repo's root conventions file and this skill's references describe the same choices, and they can drift apart when someone edits one and forgets the other. The check below finds that drift and reports it. It never fixes it on its own.

**How to tell.** The target repo has a folder containing a `SKILL.md` whose `name` is `skill-authoring-workflow`. Go by the folder, not the repo's URL, so the check works in forks and under any account.

**What to compare.** Compare the root conventions file with the copy of this skill in the target repo, not the installed copy, which may be older or newer: `references/interview.md`, `references/attribution.md`, `references/evals.md`, `references/delivery.md`, `references/skill-structure.md`, and this file. Compare only the choices the root file states. Generic material in the references, such as how to detect any repo's conventions or the format rules, has no counterpart in the root file, so its absence there isn't a difference.

If the repo has no root conventions file, there's nothing to compare. Say so in the conventions summary and carry on.

**What to do with differences.**

1. List each one: what the root file says, what the reference says, and where (file and section).
2. Add them to the open questions, and ask which side is right for each.
3. Change nothing until the author answers. Then change only the side they say is wrong.
4. If a reference changes, that's a change to this skill: bump its version and update any test that covers the rule, in the same commit. If the root file changes, include it in the commit (`SKILL.md` step 11).

Don't copy the root file's choices into the references wholesale. The references serve authors in other repos too, so a choice that only makes sense in this repo (the name of its catalog file, for example) belongs in the root file only.
