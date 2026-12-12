# agent-skills  

Workflow skills that teach AI agents how to work, not what to know.

## What's an agent skill?

An agent skill is a folder of instructions, with a `SKILL.md` file at its center, that an AI agent loads when a task calls for it. Skills can also include reference files or scripts. They let you teach an agent a repeatable way of working once, instead of explaining it in every conversation. [Learn more about agent skills](https://agentskills.io).  

## What skills are in here?

See the summary of skills and what they do in [`skills_summary.md`](skills_summary.md)

## How are these skills built?

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the conventions these skills follow, why, and where they come from.

## How do you add a skill to your AI tool?

Each skill is a folder containing a `SKILL.md` file. These skills follow the open [Agent Skills specification](https://agentskills.io/specification), so they can work in any AI tool that supports it. How you install one depends on your tool:

- **Tools that read skills from a folder** (most coding agents): clone this repo, or download it with **Code > Download ZIP**. Then copy the skill's folder (for example, `efficient-tool-builder`, not the whole repo) into your tool's skills folder.
- **Tools that install skills by upload** (most chat apps): download the skill's `.skill` file from this repo's [Releases](https://github.com/smvgarcia/agent-skills/releases) page and upload it in the tool's skills settings. A `.skill` file is a ZIP of the skill folder. If your tool only accepts `.zip` files, rename it to end in `.zip`.

**Which release to download from:** most releases are for one skill, and are named for it, with the version in the tag (for example, `efficient-tool-builder-v0.3.0`). Pick the newest release named for the skill you want. GitHub's **Latest** label marks the newest release in the whole repo, which may be for a different skill. Releases tagged `all-` and a date (for example, `all-2026-12-12`) include every skill in the repo at that point.

To find your tool's skills folder or upload option, check its documentation, or ask the agent "How do I install a skill?" After installing, make sure the skill is turned on, if your tool has a setting for that.

**Just want to try a skill once?** You can attach its files to a message and ask the agent to follow them (for example, "Follow the instructions in the attached SKILL.md while you do this."). Attach `SKILL.md` and any files in the skill's `references/` folder. Or, if your agent can open ZIP files, attach the skill's `.skill` file instead, renamed to end in `.zip` if needed. This works even in tools that don't support skills, but only for that conversation, and the agent may not use the skill unless you tell it to. To have a skill available in every conversation, install it as described above.

## How do you try a skill out?

After you install a skill, start a new conversation and ask for something the skill covers. Usually you don't need to name the skill: the agent reads each installed skill's description and loads the one that fits your request. Each skill below has example requests to try.   

If the agent doesn't use the skill, or you want to be sure it does, name the skill in your message ("Use the efficient-tool-builder skill to…"). Some tools also let you invoke a skill directly, often by typing `/` followed by its name.

For example requests to try with each skill, see [`skills_summary.md`](skills_summary.md).

## License

The skills in this repo are licensed under the [Apache License 2.0](LICENSE). You can use, change, and share them, including at work, as long as you include the license and note any changes you make.  
