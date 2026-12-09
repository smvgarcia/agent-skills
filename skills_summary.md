# Agent skills in this repo and what they do  

<div align="right">
  Updated: Dec 8, 2026
</div>

**For a Table of Contents, click the list icon next to the edit pencil icon in the upper right corner of this file**  
**This will show you all the skills in the list below**

## `efficient-tool-builder`

Keeps AI-assisted building cheap. It cuts rework, repeated full-project passes, and long conversation histories. It settles requirements in one round, builds every feature before any review, and sets the depth of verification up front, from a lint and one run against real data up to reinjecting known bugs to prove the tests catch them.

Use it when you want an AI agent to build or extend a script, CLI tool, scheduled job, or small repo with you.

**Try it:**

- "I want a Python script that checks my GitHub repos for branches older than 90 days and posts the list to Slack."
- "Let's build a small CLI that finds broken links in a folder of markdown files. It might become a CI check later."
- "Add a `--dry-run` option to the backup script we built last week." (Attach the script.)

For a new tool, the agent asks a few questions in one message before writing any code (where the code should live, how much testing you want, how thoroughly to verify), then proposes a short plan for you to confirm. For a small change to an existing tool, it skips the questions and makes the change.
