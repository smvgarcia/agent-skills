# Report template

Read this at step 10. The reader built the tool with an AI and can't check the code, so they'll act on exactly what you write. A short list of real, correctly sized issues beats a long list of everything a scan could flag.

## Contents

1. Sections, in order
2. How to write a finding
3. Writing for a non-developer
4. Check before sending
5. Length

## 1. Sections, in order

Write the report in the chat unless the maintainer asks for a file. Use short headers for these sections. Leave out any section that has nothing in it, except Overall, Describing this work in your docs, and Limits of this review, which always appear.

1. **Urgent** (only if there's a real secret or another Fix now finding): what it is and the first thing to do. For a secret: revoke it and create a new one, before anything else.
2. **Do these first** (only when there are more than three findings, or the report is long): up to three actions, most important first, one line each, each pointing to the finding or setting it comes from. For example: "1. Revoke the status page token (see Urgent). 2. Turn on two-factor authentication (see Settings). 3. Let me fix the GitHub workflow (see the first finding)." This is so a maintainer who reads nothing else still does the right things.
3. **Overall:** two or three sentences. How serious things are, what you looked at, what you ran, what you couldn't.
4. **Already done well:** specific things, so they don't undo them later. Include safety claims from the docs or comments that you confirmed in the code.
5. **Settings to check:** from step 8 and `github-settings.md`. Put this before the code findings when it holds the most valuable advice, as it often does.
6. **Findings,** riskiest first. See section 2.
7. **Smaller things:** Low findings, a sentence or two each.
8. **Privacy note,** if a personal email or other personal data appears.
9. **Describing this work in your docs:** the question and draft wording from step 9 and `attribution.md`.
10. **Limits of this review:** done by an AI, not independent, what wasn't checked and why.
11. **Questions,** if any. At most two (for example, where the tool runs).
12. **Offer:** the code changes you can make, one line each.

## 2. How to write a finding

Start with a bold lead phrase in plain words, then a short paragraph covering:

- **What it is:** where in the code, in one sentence.
- **What could happen:** who could cause it, and how likely that is for this tool.
- **Severity:** the label, and one sentence on why it isn't the label above or below.
- **The fix:** concretely, or "I can make this change".
- **How you know:** observed (ran it, tested it) or inferred from reading.

**Example:**

> **The webhook URL can end up in your log file.** When posting to Slack fails, `post_to_slack` prints an error that includes the full webhook URL, and cron saves that to `report.log`. Anyone who can read that file could post to your channel. This is **Fix soon**: it needs a failed post and access to the server, so it isn't Fix now, but it contradicts the README's promise and the URL works as a password. The fix is to print only the type of error. I confirmed this by reading the code; I didn't trigger a failure.

Name findings by consequence ("Your API token is in the code"), not category ("Information disclosure").

## 3. Writing for a non-developer

- Explain each technical term in a few words the first time it appears ("a lock file, a list of exact package versions").
- Be warm and direct. The maintainer did the responsible thing by asking.
- No scare language, and no lecturing about having used an AI.
- Say why a finding is low as well as why one is high. "This only matters if someone points the tool at a hostile fork" is useful to them.
- Be clear where you're confident and specific where you're not. Don't hedge everything.
- Prose inside sections; bullets only for lists of separate items such as settings.

## 4. Check before sending

- Branch names, file names and commands match this repo.
- Every "ran", "tested" or "verified" is something you actually did.
- No secret appears in full anywhere.
- Every fix is described at its real strength ("limits", not "prevents", unless it truly prevents).
- No setting is described as on or off unless you observed it.
- The attribution question and draft wording are included.
- The "not an independent review" line is included.
- If there are more than three findings, the report opens with "Do these first".

## 5. Length

Match the length to what you found. A tool with nothing urgent gets a short report: a few sentences for the overall view, a short "done well" list, the settings, any Low items, the docs question and the limits. Don't pad it to look thorough.
