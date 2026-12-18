<!-- human-review: edited, smvgarcia, 2026-12-16 -->
# Protecting the author's edits

Read this at step 2 when updating an existing skill or any file that already exists, again at step 11 before delivering, and at step 12. Authors spend a long time reviewing and editing some files by hand. An update must keep those edits, change only what it needs to, and show the author each change to those files before making it.

## Contents

1. Which files are protected
2. Start from the latest default branch
3. Check for human edits
4. Check unmerged branches
5. Propose changes to protected files
6. Keep every change minimal
7. Last-pass review
8. Before delivery
9. Commit trailers
10. Review markers

## 1. Which files are protected

Protected files get the full process in this file. Every other file still gets the minimal-change rule (section 6) and a listed approval.

**Defaults,** which apply unless the repo's list removes a file:

- every Markdown file outside the skill folders (README, CONTRIBUTING, the catalog, docs)
- every `SKILL.md`
- every `evals/README.md`
- any file with a review marker (section 10), wherever it is

Test fixtures under a skill's `evals/files/` aren't protected by default, since they're not real skills or docs.

**The repo's list.** If the repo has a curated-files list (for example `CURATED_FILES.md` at the root), read it from the latest default branch (section 2) and apply it to the defaults: its "Also protected" section adds files, and its "Not protected" section removes them. A list with neither section leaves the defaults as they are. It may also hold a baseline section for commits made before trailers were used (section 3). If there's no list, say you're using the defaults.

The list's format, which `scripts/check_skill.py --protected` reads:

```
## Also protected

- `docs/*.md`
- `scripts/release.py`

## Not protected

- `CHANGELOG.md`

## Before the AI-Assisted trailer

- `dbaeec7`: AI-assisted, except `CONTRIBUTING.md`, which also has the author's edits
- `86e044a`: the author's
```

Each entry is a list item holding a path or a glob in backticks, under a heading containing "Also protected" or "Not protected". A glob's `*` also matches `/`. A file under "Not protected" isn't protected even if a default or a marker covers it. The list file is always protected, whatever it says.

**Opting in.** Before changing anything, list every file the update would change, marking which are protected. Ask whether the author wants any of the others protected for this update.

The list itself is a protected file.

## 2. Start from the latest default branch

Work only from a fresh clone or fetch of the target repo's default branch. Never edit an installed copy of the skill, a copy from an earlier conversation, or files the author uploaded earlier, because any of them may be missing edits made since.

If an installed copy of the skill differs from the repo, say so and name the files that differ. The repo wins unless the author says otherwise.

If you can't get the repo's history (for example, only a ZIP), treat every protected file as containing the author's edits, and say that's the assumption.

## 3. Check for human edits

Do this for every file the update would change, before proposing anything.

1. **Label the commits.** A commit is AI-assisted if its message has an `AI-Assisted:` trailer and no `Edited-by:` trailer (section 9). Every other commit counts as human, whoever made it. For commits older than the trailers, use the baseline section of the curated-files list. If a commit is in neither, ask the author, and until they answer, treat it as human.
2. **Find what changed since the last AI-assisted commit.** For each file, find the last AI-assisted commit that touched it, then every later human commit. Tell the author explicitly, linking each commit (`https://github.com/<owner>/<repo>/commit/<sha>`) and giving one compare link from the last AI-assisted commit to the default branch (`https://github.com/<owner>/<repo>/compare/<sha>...<branch>`), which shows all those changes as one diff. If there are none, say so.
3. **Find the author's lines.** Run `git blame -w` and `git blame -w -M -C` on each file. A line is the author's if either run gives it to a human commit. Move-and-copy detection alone can credit a human line to an older commit when the same text appears elsewhere in the file.
4. **Find the author's deletions.** Blame can't see removed lines. Read the diffs of the human commits for lines they removed, and treat putting any of that text back as touching the author's edits.

## 4. Check unmerged branches

List the branches that aren't merged into the default branch (`git branch -r --no-merged origin/<branch>`). If any of them changes a file this update will also change, name the branch, link its commits, and ask how to proceed. If none overlaps, say nothing.

Two changes can merge without a conflict and still contradict each other, so the overlap matters even when git wouldn't complain.

## 5. Propose changes to protected files

Before editing a protected file, show each change as a numbered proposal:

> **Change 2 of 3, `README.md`** — touches **2 lines you edited** (in [86e044a](https://github.com/<owner>/<repo>/commit/86e044a)). Reason: the install steps now name the `.skill` file. Source: `delivery.md` section 5.
> ```diff
> -Download the ZIP from the release page.
> +Download the `.skill` file from the release page.
> ```
> Accept, reject, or reword?

Each proposal has the file, whether it touches the author's lines or deletions (section 3) and which commits they came from, one line of reason, the source, and a `diff` block with a little context. For long files, also offer a side-by-side HTML diff.

Apply only the changes the author accepts, as targeted line edits to the latest default branch copy. Never rewrite a protected file.

## 6. Keep every change minimal

This applies to every file, protected or not.

- Change only what the update needs: a fact that's now wrong, a new or renamed file, step or option, a version, a link.
- Don't reword, reflow line breaks, reorder, or fix style in passing.
- **Stop and explain** instead of proposing line edits when a change to a protected file would touch more than about 10 lines, or rework a whole section. Say what you'd change and why, and which of the author's edits it would touch, then let them choose: the larger change, a minimal fix now, or a note for later.
- Scripts sometimes need restructuring for a real fix. That's a larger change: stop and explain it too.

## 7. Last-pass review

After the accepted changes are made, re-read every changed file, and every file that refers to one, looking for things now out of step: links, step and section numbers, file names, counts ("four tiers"), and the same fact stated in another place. Report each problem as a new proposal. Never fix it silently.

## 8. Before delivery

1. Fetch the default branch again. If it has moved since you started, list the new commits, repeat section 3 for them, and rebase the work onto the new tip before making the patch.
2. For protected files, deliver only a patch or a branch, never whole replacement files. A patch records the commit it was built on, so `git am` stops with a conflict instead of overwriting newer edits. Uploading whole files through a web page replaces them and can wipe out edits made since your copy. Say this in the author's instructions (`delivery.md` section 5).
3. Run `scripts/check_skill.py` with `--protected` (step 9), and explain each warning.

## 9. Commit trailers

A trailer is a `Key: value` line at the end of a commit message. Git and GitHub can read and search them.

- **`AI-Assisted: <agent>`** goes on every commit you make, using the name you know yourself by (for example `AI-Assisted: Claude Opus 5.5` or `AI-Assisted: GitHub Copilot`). Detection matches any `AI-Assisted:` line, whatever the value.
- **`Edited-by: <name>`** is for the author to add when they change an AI-made commit before committing or applying it. A commit with this line counts as human.
- Commits the author makes themselves carry no trailer and count as human. If they upload AI-made files through a web page, tell them to add `AI-Assisted: <agent>` in the commit's description, or better, to apply the patch instead.
- Squash merges on GitHub keep the trailers by default, since the squash message includes every commit's message. Tell the author not to delete them when merging.

## 10. Review markers

A review marker is an HTML comment the author puts in a protected file, which GitHub doesn't display:

```
<!-- human-review: edited, <name>, YYYY-MM-DD -->
```

- **`edited`:** the file contains lines the author wrote or changed. It stays `edited` as long as any of those lines remain.
- **`reviewed`:** the author has read and approved the whole file, but none of its text is theirs.
- The date is when the author last reviewed or edited the file.

It goes on the first line, or for `SKILL.md`, after the frontmatter's closing `---` (a blank line in between is fine). A marker anywhere else, such as an example in a docstring, doesn't count.

Read the marker before changing a file. If the file has human commits newer than the marker's date, say so. Never add, change or remove a marker yourself, even if asked to fill it in: it records the author's own review. At delivery, remind the author about markers as `attribution.md` section 6 says. Suggest `reviewed` in place of `edited` only if every one of the author's lines has been replaced.
