# Delivering the skill

Read this at step 11, and at step 12 when delivering an update. The author should get files they can apply in a few steps, with nothing that only works in this conversation.

## Contents

1. What to deliver
2. The catalog entry
3. Making the patch
4. Packaging the `.skill` file
5. Instructions for the author
6. Updates after delivery
7. What stays manual

## 1. What to deliver

| Deliverable | Why |
|---|---|
| A patch (`.patch`) | Adds the skill and the catalog entry to the target repo in one step. |
| A ZIP of the skill folder | For authors who'd rather copy the folder in, or compare files. |
| A `.skill` file | Ready to upload to apps that install skills by upload. |

If the skill isn't going into a repo, deliver only the ZIP and the `.skill` file.

For an update, say the ZIP is for comparing files, not for copying in: copying it over the repo replaces whole files and can wipe out edits made since (`protected-files.md` section 8).

## 2. The catalog entry

If the repo has a catalog or summary file (step 2), add an entry in the same format as the others. Usually: the skill name as a heading, a short paragraph on what it does, when to use it, two or three "Try it" example requests, and a sentence on what the agent does first. Update any "Updated:" date. Any sentence about the AI's role follows `attribution.md` and uses the placeholder until approved.

## 3. Making the patch

1. Work on a branch off the observed default branch: `git checkout <DEFAULT_BRANCH> && git checkout -b add-<skill-name>`.
2. Make sure every file ends with exactly one newline, and that there's no trailing whitespace (`git am` warns about both).
3. Run `git status` and stage only the skill folder, the catalog file, and any root conventions file the author agreed to change (`git add <skill-name> <catalog-file>`), not `git add -A`: downloads, caches and test output left in the repo folder would otherwise end up in the patch. Then commit with a clear message, `Add <skill-name> skill`, ending with an `AI-Assisted: <agent>` trailer (`protected-files.md` section 9), and check the file list with `git show --stat HEAD`.
4. `git format-patch <DEFAULT_BRANCH> --stdout > add-<skill-name>.patch`
5. Check it applies: clone the default branch fresh into a temporary folder, `git am` the patch there, and run `scripts/check_skill.py` on the result.

## 4. Packaging the `.skill` file

A `.skill` file is a ZIP of the skill folder (the folder itself, not just its contents). If the repo has a release workflow that builds them, match what it includes and excludes; commonly it leaves out `evals/`, `__pycache__/` and `.DS_Store`.

Run `bash scripts/package_skill.sh <skill-folder> <output-folder>`. It does this, and prints the file list so you can check it.

**For Gemini,** the `.skill` file has uploaded fine in testing, though Google's help says it shouldn't (`conventions.md` section 4). If a Gemini upload fails, add `--gemini`: it builds `<skill-name>-gemini.zip` with `SKILL.md` at the top of the zip instead of inside a folder, leaves out `evals/` and hidden files, and warns about Gemini's size and file limits and about scripts that Gemini in Chrome won't accept. Offer it when the author mentions a failed Gemini upload; don't build it by default.

## 5. Instructions for the author

Put these under a **To apply it** heading next to each patch, every time, including small follow-up patches. Give the steps with the real branch name and file names, assuming the patch is in the folder above their clone:

```
git checkout <DEFAULT_BRANCH> && git pull
git checkout -b add-<skill-name>
git am ../add-<skill-name>.patch
git push -u origin add-<skill-name>
```

Then: "Open a pull request on GitHub, and merge it when you're happy." And: "If `git am` stops with a conflict, run `git am --abort` and tell me; I'll rebuild the patch on the latest default branch."

Add, as needed:

- If two patches from this conversation touch different folders, say they can be applied in either order.
- If a patch replaces one delivered earlier, say to apply it to a fresh branch off the default branch instead.
- Remind the author of anything still open: the attribution question, and running the tests in a fresh setting.
- Apply the patch rather than uploading the files through GitHub's web page: an upload replaces whole files and can wipe out edits made since this copy (`protected-files.md` section 8).
- If they change the patch before committing it, add an `Edited-by: <name>` trailer to the commit message.

## 6. Updates after delivery

When the author asks for changes after delivery:

1. Make the change on the same branch.
2. Update the matching test expectations in the same commit, and the evals README if a test's purpose changed.
3. If the author hasn't applied the earlier patch yet, amend the commit (`git commit --amend`) so there's still one patch; say it replaces the earlier one. If they have, make a new commit and a new patch on top.
4. Follow `protected-files.md` again for the new change: fetch the default branch, check for human edits since the last delivery, and propose changes to protected files as diffs.
5. Bump `metadata.version` if the repo uses one: minor for a behaviour change, patch for a wording fix.
6. Re-run `scripts/check_skill.py` and the validator, and regenerate all three deliverables.

## 7. What stays manual

- Publishing a release (which, in repos with a release workflow, builds and attaches the `.skill` files).
- Running the tests in a fresh setting.
- Approving the attribution wording.

Say these are the author's to do; don't present them as done.
