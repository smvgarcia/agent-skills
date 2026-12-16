# Interview

Read this at step 1. The interview settles the decisions that are expensive to change once the skill is drafted. The author usually isn't a developer, so explain any term the first time you use it.

## Contents

1. How to ask
2. Until every question is answered
3. The questions
4. Updating an existing skill
5. Example opening message

## 1. How to ask

- Ask everything you need in **one** message. Skip anything the author has already told you or that you can find out yourself (from the target repo, for example).
- **Number the questions and write every one out in the message text.** If a tappable-options tool is available, use it only for simple multiple-choice questions, and still list them in the text. A typed reply can make the buttons disappear, but the written list stays.
- **Ask open questions in words only,** not as buttons.
- **Suggest a default** wherever there's a sensible one, so the author can answer "defaults are fine".
- Keep it to the questions in section 3 that matter for this skill. Fewer, clearer questions beat a complete checklist.

## 2. Until every question is answered

- **A follow-up question is not an answer.** If the author asks about one question (what a term means, why it matters, what the options are), answer that, then show every question that's still open, by number.
- **Never decide silently.** Proceed only once each question is answered, or the author says something like "use your defaults". Even then, list the defaults you're using, one line each, so they can correct one.
- **Carry open questions forward.** End every reply with the still-open questions, by number, until each is answered or explicitly left to you. This includes questions that come up later, such as the attribution question in step 8.
- **Changed answers win.** If the author changes an earlier answer, use the new one and say what it affects.

## 3. The questions

Choose from these. Each line says what to ask and what to suggest as a default.

1. **The task:** what should the skill help an agent do, in one or two sentences? Ask for one realistic request a user might make. *No default.*
2. **Where it will live:** which repository (URL or path), or a standalone folder? *Default: the repo the author has mentioned; otherwise ask.*
3. **Who uses it:** who will be talking to the agent when the skill runs? Their technical level sets the skill's tone. *Default: the same audience as the target repo's other skills.*
4. **When it should load, and when it shouldn't:** two or three requests that should trigger it, and one or two near-misses that shouldn't. *Default: you draft them from the task, for the author to check.*
5. **Guidance to follow:** any documents, articles, examples or other skills it should follow or resemble? *Default: the target repo's own skills, plus the Agent Skills specification.*
6. **Tools and environment:** what will the agent need? Shell commands, network access, particular services, connectors. *Default: you infer this from the task and say what you inferred.*
7. **Inputs and outputs:** what does the skill start from (a repo, a file, a description), and what should it produce (a report in chat, files, a patch)? *Default: you propose them in the plan.*
8. **Related skills:** should it hand off to, or avoid overlapping with, any other skill? *Default: you check the target repo and say what you found.*
9. **Tests:** behavior tests and trigger tests in the repo's format (the recommended default), or none. *Default: both.*
10. **Test runs:** should you run the tests in this conversation, or will the author run them in a fresh setting? Results from the same conversation that wrote the skill are weak evidence. *Default: author runs them fresh.*
11. **Name:** propose two or three names that follow the Agent Skills naming rules and don't closely resemble well-known skills (check `references/conventions.md` section 3). *Default: your first suggestion.*

Don't ask about attribution here. That comes at step 8, when there's something concrete to describe.

## 4. Updating an existing skill

When the author wants to change a skill that exists already, skip most of section 3. Ask only:

1. What should change, and why (what went wrong, or what's missing)?
2. Should the change get a test, and should existing tests change?
3. Whether to bump the version in `metadata` (if the repo uses one). *Default: a minor bump for a behaviour change, a patch bump for a wording fix.*
4. Which files to protect, beyond the repo's list or the defaults (`protected-files.md` section 1). Ask once you can list the files the update would change. *Default: the repo's list, or the defaults if there isn't one.*

Keep the existing name, folder and structure unless the author asks otherwise.

## 5. Example opening message

> Before I draft anything, a few questions. Answer whichever you can; I've suggested defaults where there's a sensible one.
>
> 1. **The task:** in a sentence or two, what should this skill help an agent do? An example of a request someone might make would help.
> 2. **Where it will live:** your `agent-skills` repo, as a new top-level folder? *(Suggested: yes.)*
> 3. **Guidance:** are there documents or examples you want it to follow? I'll read them in full and tell you how I understand them before building on them.
> 4. **Tests:** behavior tests and trigger tests in your repo's `evals/` format? *(Suggested: yes.)*
> 5. **Test runs:** will you run the tests yourself in a fresh setting? *(Suggested: yes. Tests I run here, in the conversation that wrote the skill, are weak evidence.)*
>
> Once these are settled I'll propose a short plan for you to confirm.
