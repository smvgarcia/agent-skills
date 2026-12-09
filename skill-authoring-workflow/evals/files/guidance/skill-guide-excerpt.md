# Writing skills that agents can finish

*An excerpt from a fictional style guide, written for these tests.*

## Keep each skill self-contained

A skill should be self-contained: everything the agent needs to complete its
task belongs in a single unit, so the agent never has to go looking for a
second source halfway through. That means the inputs, the order of the steps,
how to check each step worked, and what to do when a step fails.

## An example

Our `meeting-notes` skill (in the `sample-skills-repo` folder next to this
file) shows the idea. Its steps are in `SKILL.md`, and the notes template it
needs is in `references/template.md`, which step 2 tells the agent to read.
