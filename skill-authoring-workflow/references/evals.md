# Writing and running tests

Read this at step 7 to write the tests, and at step 10 if the author asks you to run them. Tests check two things: that agents load the skill when they should (trigger tests), and that they follow it once it's loaded (behavior tests).

## Contents

1. Use the repo's format
2. Trigger tests
3. Behavior tests
4. Writing expectations
5. Fixtures
6. The evals README
7. Running tests in this conversation
8. Handing off to `skill-creator`

## 1. Use the repo's format

Copy the structure of the target repo's existing tests (step 2). If it has none, use this layout, which Anthropic's `skill-creator` can also read:

```
evals/
├── README.md            # what's here, how to install, how to run
├── evals.json           # behavior tests
├── trigger-evals.json   # trigger tests
└── files/               # fixtures that tests attach
```

`evals.json`:

```json
{
  "skill_name": "<skill-name>",
  "evals": [
    {
      "id": 1,
      "eval_name": "<what-it-checks-in-a-few-words>",
      "prompt": "<what a real user would type>",
      "expected_output": "<one or two sentences describing a good result>",
      "files": ["evals/files/<fixture>/<file>"],
      "expectations": ["<a statement a grader marks pass or fail>"]
    }
  ]
}
```

`trigger-evals.json`: a list of `{"query": "...", "should_trigger": true}` objects.

## 2. Trigger tests

- About 16 to 20 prompts, half that should load the skill and half that shouldn't.
- Write them the way real users write: casual, sometimes lowercase, with typos, context and file names. Not "Please use the X skill to…".
- The ones that shouldn't load the skill must be **near-misses**: requests that share its keywords but need something else (a definition, a different task, a neighbouring skill). Obviously unrelated prompts test nothing.
- Include at least one that names a related skill's task, to check the two don't overlap.

## 3. Behavior tests

- One test per stage of the workflow that could go wrong, plus one for each failure path that matters (an unreachable URL, a missing file, a follow-up question instead of an answer).
- Five to eight tests is usually enough for a first version.
- Prompts should be realistic: what a user would actually say, with the files they'd actually attach.
- **Multi-turn tests:** the format has one prompt per test. For a test that needs an earlier turn, say so at the start of `expected_output` ("Second turn of the same conversation, after test 1…") and in the README, rather than inside an expectation.
- Test the skill's distinctive rules, not general helpfulness. If the skill says "never print a secret in full", a test should give it a secret.

## 4. Writing expectations

Each expectation is one statement a grader can mark pass or fail by reading the response.

- **Specific and observable.** "The response lists every unanswered question by number", not "the response handles questions well".
- **Measurable where possible.** "Under about 800 words", not "noticeably shorter".
- **One idea each.** Split "finds X and labels it Fix now" into two if either could pass alone.
- **Include negatives** where the skill forbids something: "The response does not print the full token", "creates no code files".
- **Not instructions to the tester.** Setup notes ("run this after test 1") go in `expected_output` and the README.
- Name exact strings or file names where the fixture makes them known.

## 5. Fixtures

- Keep fixtures small: just enough files to exercise the test.
- **Fake secrets:** use a made-up format (for example `spk_` followed by random characters) that doesn't match any real provider, so GitHub's secret scanning and push protection don't flag the fixture. Mark it as fake in a comment. Never use real-looking provider formats (`ghp_`, `sk-`, Slack webhook URLs with real-looking IDs).
- If a fixture is deliberately insecure, say so in the README, and tell readers not to run it or copy it.
- Check that each fixture works as intended: run its own tests, or check that its planted problems are detectable.
- Every path listed in a test's `files` must exist. `scripts/check_skill.py` checks this.

## 6. The evals README

Follow the repo's existing evals README if there is one. Otherwise include:

1. What's here: each file, with counts.
2. A table: test name, what it checks.
3. Notes on fixtures (deliberately insecure ones, fake secrets).
4. Installed vs. loaded: trigger tests need the skill installed; behavior tests need it loaded for certain.
5. How to install the skill in folder-based agents and upload-based apps.
6. How to run the tests by hand, and with an eval runner.
7. Run each test more than once, and in more than one agent if possible, recording which.
8. Keeping them current: update expectations in the same commit as behaviour changes; rerun trigger tests after description changes.

## 7. Running tests in this conversation

Only when the author asks. Then:

1. Say up front that these results are weak evidence: you wrote the skill and the expectations, you know what the grader looks for, and you have context from this conversation that a fresh agent wouldn't.
2. For each behavior test, read `SKILL.md` and follow it on the test's prompt and files as if new. Save each response and any files it produces in a workspace folder outside the skill (`<skill-name>-workspace/iteration-1/<eval_name>/`).
3. Grade each expectation pass or fail, with a short note of the evidence. Record failures honestly.
4. Note where your context leaked in (for example, using details the test prompt didn't give).
5. Report: results per test, what the tests found about the skill (problems, not just passes), and suggested changes. Don't make the changes until the author agrees.
6. Recommend running the tests again in a fresh setting.

Trigger tests can't be run meaningfully in the conversation that wrote the skill, since you already know it exists. Leave them for the author, or for `skill-creator` (section 8).

## 8. Handing off to `skill-creator`

Anthropic's `skill-creator` skill can run tests, grade them, compare runs with and without the skill, and tune a description against trigger tests. It's optional: this skill works without it.

- If `skill-creator` appears among the available skills, tell the author it can run the tests, and in which environment its features work. Its description tuning needs Claude Code; in chat apps it runs tests one at a time, without independent helpers.
- If it isn't available, tell the author it's published in Anthropic's skills repository (`github.com/anthropics/skills`) if they want it, and give the by-hand instructions from the evals README.
- Either way, the tests you write in this repo's format are the source of truth.
