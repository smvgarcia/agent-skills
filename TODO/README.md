# Planned work

Each file here is a handoff: one task, written so a new conversation or contributor can pick it up without the history. Each says what to do, what it depends on, what we know (and how sure we are), and what to ask the author. The pull request that finishes a task deletes its handoff; git history keeps it.

Some tasks connect to work in [uc-cdis/gen3-agent-skills](https://github.com/uc-cdis/gen3-agent-skills/tree/main/TODO), which has its own `TODO/` folder.

## The tasks

Neither depends on the other, or on anything else; do them in either order.

- **[skill-authoring-workflow's next release](skill-authoring-workflow-next-release.md):** suggest a `compatibility` line for skills with scripts, stop counting merge commits as hand edits, and fix the "Updated:" mismatch in `CONTRIBUTING.md`. It can include the results of gen3-agent-skills' Gemini upload tests, if they're ready, but shouldn't wait for them.
- **[Reword the attribution lines](attribution-wording.md)** in this repo. The other half is in gen3-agent-skills' `TODO/`.
