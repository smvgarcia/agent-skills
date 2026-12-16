<!-- human-review: reviewed, smvgarcia, 2026-12-16 -->

# Agent skills in this repo and what they do  

<div align="right">
  Updated: Dec 15, 2026
</div>

*To see a Table of Contents, click the list icon next to the edit pencil icon in the upper right corner of this file.*  
*This will show you all the skills in the list below*

## `efficient-tool-builder`

Keeps AI-assisted building cheap. It cuts rework, repeated full-project passes, and long conversation histories. It settles requirements in one round, builds every feature before any review, and sets the depth of verification up front, from a lint and one run against real data up to reinjecting known bugs to prove the tests catch them.

Use it when you want an AI agent to build or extend a script, CLI tool, scheduled job, or small repo with you.

**Try it:**

- "I want a Python script that checks my GitHub repos for branches older than 90 days and posts the list to Slack."
- "Let's build a small CLI that finds broken links in a folder of markdown files. It might become a CI check later."
- "Add a `--dry-run` option to the backup script we built last week." (Attach the script.)

For a new tool, the agent asks a few questions in one message before writing any code (where the code should live, how much testing you want, how thoroughly to verify), then proposes a short plan for you to confirm. For a small change to an existing tool, it skips the questions and makes the change.

## `ai-tool-security-review`

Reviews the security of a small tool that an AI mostly wrote, for a maintainer who isn't a developer. It checks the code, git history, dependencies, deployment files and CI, and ranks what it finds as Fix now, Fix soon or Low, in plain language. It tells you which GitHub settings to check rather than guessing whether they're on, and asks how you want to describe the AI's role and the security work in your docs. It makes code fixes only if you ask, on a branch, with tests and a patch to apply.

Use it before you share an AI-built tool, schedule it to run unattended, or make its repo public.

**Try it:**

- "I built this Slack bot with ChatGPT and I'm not a programmer. Can you do a security review? Here's the repo: github.com/…"
- "Is this script safe to run on our shared server every night?" (Attach the files.)
- "Please make the fixes from your review." (After a review.)

The agent reads the whole repo, including its history, runs the tests and a dependency check where it can, and writes a report with settings for you to check and suggested wording for your README. It doesn't change any code until you ask.

## `skill-authoring-workflow`

Guides you through creating or updating a skill, [the way the skills in this repo were made](CONTRIBUTING.md). It interviews you first, keeping any unanswered questions visible until you answer them, and reads any guidance you want followed, confirming its understanding with you before building on it. It then drafts a skill that matches your repo's conventions, writes tests, checks the package, and delivers a patch and a `.skill` file. It asks how you want to describe the AI's role rather than guessing.

Use it when you want to turn a way of working into a skill, add a skill to a skills repo, or change an existing skill.

**Try it:**

- "Let's turn what we just did into a skill for my agent-skills repo."
- "I want a skill that drafts our weekly release notes from merged pull requests. Please follow this guide." (Attach or link the guide.)
- "Update my meeting-notes skill so it asks who the notes are for first." (Attach the repo or skill folder.)

The agent starts with a short set of numbered questions and waits for your answers. It proposes a plan for you to confirm before writing anything.
