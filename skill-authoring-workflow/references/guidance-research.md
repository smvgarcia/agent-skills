# Reading guidance documents

Read this at step 3, whenever the author names a document, article, example or other skill for the new skill to follow. The goal is to understand the guidance the way the author means it, and to confirm that understanding before anything is built on it. Misreading a single sentence of guidance can send the whole design the wrong way.

## Contents

1. Get the full text
2. Read it against examples
3. Write your interpretation and confirm it
4. Check it against the other requirements
5. When something goes wrong

## 1. Get the full text

- Fetch each document in full with a URL-fetching tool or `curl`. Search-result snippets and summaries aren't enough: they drop context, and often the sentence that matters.
- Confirm you got the right document (title, date, the section the author pointed to) and read it, including the parts around the section they named.
- If you can only get fragments (blocked site, paywall, search snippets only), tell the author and ask them to paste the relevant section. Don't build on fragments.
- Note each document's date. Guidance about agent tools changes quickly.

## 2. Read it against examples

Guidance often uses words like "artifact", "self-contained" or "one file" loosely. Before deciding what a phrase means, look at how the document's own examples, or the examples it links to, actually do it.

- If the guidance comes from an organization that publishes skills, open several of them and see how they're structured.
- If the author pointed to existing skills, read the whole folder, not just `SKILL.md`: the references, scripts, evals and how `SKILL.md` points to them.
- Prefer the interpretation that matches what the examples do. If the text and the examples seem to disagree, say so.

**Example of a misreading to avoid.** A guide says a skill's distinguishing property is that parameters, ordering, verification and failure recovery all live "in one artifact", so the agent never needs a second retrieval. Read alone, that might mean everything must go inside `SKILL.md`. But the same organization's published skills each ship as one folder with many reference files, and `SKILL.md` names which file to read at each step. The "artifact" is the skill package. Checking the examples first would have avoided moving all the references into one long file.

## 3. Write your interpretation and confirm it

Before planning, tell the author, in your own words:

1. Which documents you read, and how (fetched in full, pasted, or only partly available).
2. What you understand each key point to require of this skill, one line each.
3. Any point you're unsure of, with the two readings you're choosing between and which one the examples support.
4. Any conflict with the author's other requirements (section 4).

Then ask them to confirm or correct it. Add the question to the open questions (see `interview.md` section 2). Don't plan or draft on an unconfirmed interpretation.

Keep quotations short: paraphrase the guidance, and quote only the few words that carry the meaning in question.

## 4. Check it against the other requirements

Compare the guidance with:

- the author's answers from the interview
- the target repo's conventions (`conventions.md`)
- the Agent Skills format rules (`conventions.md` section 2)

For each conflict, say which requirements disagree, what each would mean for the skill, and which you'd suggest following. Let the author decide. If there's no conflict, say that too.

## 5. When something goes wrong

| Problem | What to do |
|---|---|
| The document can't be fetched | Say which URL failed and why (blocked, not found, needs login). Ask the author to paste it. |
| Only fragments are available | Say so; ask for the relevant section in full. |
| The author pastes a section | Use the pasted text as the source. Ask whether there's surrounding context you should see. |
| The author says you misread it | Thank them, restate the corrected reading in your own words, and check what you've already built that depended on the old reading. List what will change before changing it. |
| Two documents disagree | Present both readings and let the author choose. |
