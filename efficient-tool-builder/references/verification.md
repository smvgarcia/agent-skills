# Verification tiers

Read this at step 4. The tier sets how much checking happens before the tool is called done.

## Contents

1. Choosing a tier
2. The tiers
3. Reporting the results

## 1. Choosing a tier

Use the tier the user chose at kickoff (`VERIFY_TIER`). If they didn't choose, use **light** for drafts, and suggest **full** before anything is published or scheduled.

## 2. The tiers

| Tier | What to run |
|---|---|
| **Light** | Lint, plus one run against real data (or the user runs it, if the agent can't reach the data). |
| **Standard** | Light, plus the test suite, plus one run of each deployment path (for example, the cron wrapper with `--dry-run`). |
| **Full** | Standard, plus end-to-end runs against fakes of external services, plus reinjecting known bugs to prove the tests catch them. Use this before a public release or an unattended scheduled job. |

## 3. Reporting the results

Report in a few lines:

- what ran
- what passed
- anything that failed, what you did about it, and the result of the re-run (step 4, "If it fails")
- anything that couldn't be checked, and why
