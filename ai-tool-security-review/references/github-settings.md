# Settings the maintainer must check

Read this at step 8. Most protections that matter live in settings you can't see without the maintainer's login. The rule: **never say or imply a setting is on or off unless you observed it.** Present everything else as something for the maintainer to check.

## Contents

1. What you can and can't observe
2. GitHub settings to choose from
3. How to write each one in the report
4. Outside GitHub

## 1. What you can and can't observe

| Source | What it can show | Limits |
|---|---|---|
| `git clone`, `git ls-remote`, `git remote show origin` | Branches, tags, the default branch, full history | None for public repos. |
| Anonymous `https://api.github.com/repos/OWNER/REPO` | Default branch, visibility, license, whether it's a fork or archived | 60 requests an hour per IP; often fails from shared machines. |
| Files in the repo | `.github/dependabot.yml`, workflows, `SECURITY.md`, `CODEOWNERS` | Shows intent, not the settings themselves. A `dependabot.yml` doesn't mean Dependabot *alerts* are on. |
| Anything else below | Nothing | Needs the owner's login. |

If a lookup fails, say so and say why ("GitHub rate-limited the lookup").

## 2. GitHub settings to choose from

Include only the rows that apply to this tool. Use the repo's real default branch name, if you observed it.

| Setting | Where | Include when |
|---|---|---|
| Two-factor authentication on the owner's account (passkey or authenticator app over SMS) | GitHub → Settings → Password and authentication | Always. Whoever controls the account controls the code everyone runs. |
| Who has write access | Repo → Settings → Collaborators and teams | Always. |
| Old personal access tokens and authorized apps | GitHub → Settings → Developer settings; Applications | Always; urgent if a token was ever pasted into a chat, script or CI file. |
| Branch protection on `DEFAULT_BRANCH`: block force pushes, restrict deletion, require a pull request (and passing CI, if CI exists) | Repo → Settings → Rules → Rulesets → New branch ruleset | Always; most important if anything auto-updates from the repo. |
| Private vulnerability reporting | Repo → Settings → Code security (or Security → Advanced Security) | Public repos. Pair with a `SECURITY.md`. |
| Dependabot alerts and security updates | Same page | Any repo with dependencies. |
| Secret scanning and push protection | Same page | Always. Free for public repos; for private repos say "if your plan includes it". |
| Code scanning (CodeQL) default setup | Same page | Public repos in a supported language. |
| Workflow permissions set to read-only | Repo → Settings → Actions → General → Workflow permissions | Repos with GitHub Actions. |
| Approval for workflows from outside contributors | Same page, fork pull request workflows | Public repos with GitHub Actions. |
| Repository secrets reviewed and rotated if ever exposed | Repo → Settings → Secrets and variables → Actions | Repos with Actions secrets. |
| Keep email private; block pushes that expose it | GitHub → Settings → Emails | Only if a personal email appears in commits and they may prefer privacy. |

## 3. How to write each one in the report

For each setting you include, write:

1. An instruction to check it, not a claim about it: "Check that…" or "If it isn't on already, turn on…".
2. Where to find it, from the table.
3. One sentence on why it matters for *this* tool (for example "The cron job pulls from `main`, so whoever can push to `main` can run code on your server").

Then add one line: GitHub's menus change from time to time, so the path may differ slightly.

**Example:**

> **Turn on two-factor authentication, if it isn't already** (GitHub → Settings → Password and authentication). I can't see this setting. It matters most here because your server runs whatever is on `main`, so your account's security is effectively the server's security.

## 4. Outside GitHub

The same rule applies to anything else you can't see. Ask, or give the maintainer a way to check:

- Who can read secret files on the server: `ls -l <file>` should show `-rw-------` owned by the job's user.
- Who is in the chat channel or mailing list that receives the tool's output.
- Cloud or cluster settings: who can read the Kubernetes secret, whether network policies are enforced.
- Whether a secret was ever pasted into a chat, ticket, document or AI conversation. If so, revoke and replace it.
