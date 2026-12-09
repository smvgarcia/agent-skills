# Repo conventions and the Agent Skills format

Read this at step 2. A new skill should look like it belongs in its repo, and must follow the Agent Skills format so it loads in any compatible agent. Detect the repo's conventions from its files; don't assume them.

## Contents

1. Detecting the target repo's conventions
2. The Agent Skills format: hard rules
3. Naming
4. Agent-specific limits
5. When the repo's conventions and the format disagree
6. Conventions summary template

## 1. Detecting the target repo's conventions

Clone or open the repo, then check each item. Record what you **observed**; write "not found" rather than guessing.

| Item | How to find it |
|---|---|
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
Catalog/summary: <file, entry format, date line?>
Release: <workflow? includes/excludes>
Not found: <items>
```
