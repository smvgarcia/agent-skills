# agent-skills  

Workflow skills that teach AI agents how to work, not what to know.

## Agent skills and what they do  

### `efficient-tool-builder`  

Keeps AI-assisted building cheap. It cuts rework, repeated full-project passes, and long conversation histories. It settles requirements in one round, builds every feature before any review, and sets the depth of verification up front, from a lint and one run against real data up to reinjecting known bugs to prove the tests catch them.

Use it when you want an AI agent to build or extend a script, CLI tool, scheduled job, or small repo with you.

## How to install (ie, use) a skill

Each skill is a folder containing a `SKILL.md` file. These skills follow the open [Agent Skills specification](https://agentskills.io), so they can work in any AI tool that supports it.  

To install one, copy the skill's folder, then follow your AI tool's instructions for adding a skill. (Get instructions in the tool's documentation, or ask the agent "How do I install a skill?".)  

Some tools install a skill by uploading a single ZIP file instead of a folder. For those, download the `.skill` file from this repo's [Releases](https://github.com/smvgarcia/agent-skills/releases) page. It's a ZIP of the skill folder, ready to upload.  

## License

The skills in this repo are licensed under the [Apache License 2.0](LICENSE). You can use, change, and share them, including at work, as long as you include the license and note any changes you make.  
