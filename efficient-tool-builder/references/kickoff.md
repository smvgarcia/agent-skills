# Kickoff

Read this at step 1. The kickoff settles the decisions that are expensive to change once the tool is built, in one round of questions.

## Contents

1. How to ask
2. The questions
3. Until every question is answered

## 1. How to ask

- Ask everything in **one** message. Skip anything the user has already answered.
- **Number the questions and write every one out in the message text.** If a tappable-options tool is available, use it only for the simple multiple-choice questions, and still list them in the text. A typed reply can make the buttons disappear, but the written list stays.
- **Ask open questions in words only,** not as buttons.
- **Suggest a default** for any question that has a sensible one, so the user can answer "defaults are fine".
- Say that you'll propose a short plan for them to confirm before building (step 2).

## 2. The questions

1. **What it does:** inputs, outputs, and one example of the expected result.
2. **Home:**
   - a standalone repo (whose account? what name?)
   - inside an existing repo
   - just a local script
3. **Audience:** just the user, their team, or the public. This sets the tone and depth of the docs.
4. **Environment:**
   - the user's OS
   - Python (or other) version
   - which external services the tool calls, and whether the user or the agent will run the steps that need network access
5. **Deliverables:** the core script, plus optional extras (scheduled job, Slack or other notifications, CI check, a second helper tool). Mark which extras are wanted *now* and which are just ideas.
6. **Tests:** none, a lean suite covering only the risky logic (the recommended default), or thorough.
7. **Verification depth** (see `verification.md`): light, standard or full.
8. **License,** if the code will be public. Suggest Apache-2.0 or MIT.

## 3. Until every question is answered

- **A follow-up question is not an answer.** If the user asks about one question (what something means, why it matters), answer that, then show every question that's still open, by number.
- **Never decide silently.** Proceed only once each question is answered, or the user says something like "use your defaults". Even then, list the defaults you're using in one line each, so the user can correct one.
- **Carry open questions forward.** End every reply with the still-open questions, by number, until each is answered or explicitly left to you.
- **Changed answers win.** If the user changes an earlier answer, use the new one and say what it affects.
