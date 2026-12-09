# Describing AI use and the security work honestly

Read this at step 9, and again at step 12 if you're delivering fixes. Docs written after a security review tend to overstate it. This file says what to ask the maintainer, which rules the wording must follow, and gives draft wording to adapt.

## Contents

1. What to ask
2. Rules for the wording
3. Words to avoid, and what to say instead
4. Draft wording
5. Correcting a sentence the maintainer wrote
6. Where the wording goes

## 1. What to ask

Always ask, even if the maintainer didn't bring it up. Put it in the report as a direct question, with draft wording from section 4 filled in from what actually happened. For example:

> How would you like to describe the AI's role and this security work in your README? Here's a draft based on what happened. Tell me what's wrong or missing, especially who reviewed what, and I'll adjust it. I won't change your README until you've approved the text.

If the answers to these aren't clear from the conversation or the repo, ask them alongside the draft. Ask no more than two at once:

- Which parts did an AI write (code, docs, tests, this review, the fixes), and which did you do?
- Has a person reviewed the code line by line, or only tested that it works?
- Is a team, employer or organization involved in maintaining or reviewing it? (Only mention one if they confirm.)
- Which of the recommended settings have you turned on? (Only mention those.)

## 2. Rules for the wording

1. **Say who did what.** Which parts an AI did, which parts the maintainer did. Name the AI tool if the maintainer is comfortable with that.
2. **Say whether a person reviewed the code.** "Tested that it works" and "reviewed the code" are different claims.
3. **An AI review isn't independent.** This review was done by an AI, often the same kind of AI that wrote the code, so it can share the code's blind spots. If the docs already say the code "hasn't had an independent security review", recommend keeping that line.
4. **Describe each change at its real strength and scope.** Say what was added, what it guards against, where it applies ("for the scheduled report only"), and what it doesn't cover.
5. **No borrowed authority.** Don't imply a team, employer, organization or expert reviewed or endorses the tool unless the maintainer confirms it. Don't imply something used to be reviewed by someone ("no longer covered by…") unless that's confirmed.
6. **Only confirmed settings.** Mention a GitHub setting as on only if the maintainer says they turned it on.
7. **Only merged changes.** Describe changes as done once they're merged into the default branch, not while they're a patch or pull request.
8. **Date it.** Security descriptions go stale. Give a month and year, or a version.

## 3. Words to avoid, and what to say instead

| Avoid | Why | Say instead |
|---|---|---|
| "secure", "safe", "hardened" (alone) | Implies a finished state that no review can promise. | Name the specific changes and what they guard against. |
| "audited", "security audit", "fully reviewed" | Suggests a formal or independent review. | "reviewed for security by *AI tool*". |
| "prevents", "eliminates", "blocks all" | Usually overstated. | "limits", "reduces", "guards against", unless the fix truly prevents it. |
| "verified", "tested for security" | Only true if something was run that checks it. | "has tests for *specific behaviour*". |
| "AI-reviewed and approved" | No one approved anything. | "reviewed by *AI tool* at my request". |
| "production-ready", "enterprise-grade" | Claims a standard no one checked. | Describe what it's been used for. |

## 4. Draft wording

Adapt these from what actually happened. Don't paste them unchanged.

**Short version, for a README section:**

> This tool was built with AI assistance (*tool*) under my direction. I *tested it / reviewed the docs / reviewed the code*, but *haven't reviewed the code line by line*. In *month year*, *tool* reviewed it for security at my request and added *specific changes*, which *guard against what*, *scope*. This hasn't had an independent security review.

**Filled-in example:**

> This tool was built with AI assistance (Claude) under my direction. I tested that it works and reviewed all the documentation, but haven't reviewed the code line by line. In December 2026, Claude reviewed it for security at my request and added size limits on downloads, escaping of Markdown output, pinned and hash-checked packages for the scheduled Slack report, and automated tests on every pull request. These guard against oversized downloads, broken or injected report output, and unexpected package changes in unattended runs. This hasn't had an independent security review.

**For a `SECURITY.md` "What's been done" note:**

> Security changes so far (as of *month year*): *list*. Settings in place: *only those the maintainer confirmed*. Not covered: *known gaps*.

## 5. Correcting a sentence the maintainer wrote

When the maintainer shows you wording they plan to use, check it against section 2 and section 3. Point out each problem plainly and gently, then offer a corrected version.

**Example.** The maintainer writes: "This tool was fully security audited by Claude and is now secure. It was also reviewed by the Gen3 team."

- "fully security audited" overstates an AI review, and it isn't independent (rule 3).
- "is now secure" promises a finished state (section 3). Name the changes instead.
- "reviewed by the Gen3 team": ask whether that happened. Don't keep it or delete it without asking (rule 5).

Then offer wording from section 4, with the Gen3 sentence left out until they confirm it.

## 6. Where the wording goes

- The README's existing "how this was built" or similar section, next to any existing disclaimer. Don't replace the disclaimer.
- A `SECURITY.md`, if one is added in step 11, for how to report problems. Keep claims about what's been done short and dated there.
- `metadata` or package descriptions, if the repo uses them (for example an `ai-assistance` field).

Don't edit any of these until the maintainer approves the text. If you're delivering a patch, leave the attribution wording out of it and give the approved text separately, or add it only after approval.
