---
name: unslop
description: "Write clear docs, PR text and commit messages, and remove AI writing patterns. Use for docs, READMEs, RFCs, PR descriptions and commit messages."
disable-model-invocation: true
---

# Unslop and technical writing

Write so a tired engineer understands on the first read, without AI writing patterns. Preserve meaning and match the intended tone. When a rule makes a sentence worse, fix the sentence another way or leave it alone.

Run [check_prose.py](scripts/check_prose.py) with `--doc` on every doc, pull request text or commit message before it goes out, and fix what it names. Keep a flagged line only when it is right as it stands, such as a quotation. Replies have no such check, so its rules stay listed below.

## Document structure and mode

For docs, READMEs and RFCs, pick one Diátaxis mode per document and do not mix modes (split and link instead):

- **Tutorial:** learning by doing; say what the learner builds and what each step produces.
- **How-to:** steps to a goal; assume competence, action only, name by the task.
- **Reference:** dry, complete facts for lookup, mirroring the thing described.
- **Explanation:** one bounded topic; context, constraints, alternatives and opinion belong here.

For docs, PR descriptions and commit messages:

- Write the real symbol, file, flag or command name, not a synonym. Indent code snippets with tabs, write real paths, make counts and tree claims true at the commit that lands them, and give the command that regenerates them.
- Talk to the reader as "you" in present tense. Write instructions as direct commands, one instruction per sentence, condition or warning before the step it guards.
- Mix sentence lengths, keep headings specific, use numbered lists for sequences and bullets for the rest, link with words that say where the link goes, and put code in code font and UI elements in bold.
- Leave no sentence open to two readings: keep "only" and "not" next to what they change, break up long noun strings, make every "it", "they" and "this" point at one obvious thing, and skip idioms.
- A PR body is a briefing readable in under a minute; link logs, SHA lists and metric tables instead of pasting them. Product UI strings follow product copy guidelines, not this skill.

## Sentence rules

Rule numbers are stable ids that other skills cite. A removed rule leaves a gap.

3. No trailing "-ing" phrases that add no fact ("highlighting...", "ensuring...").
5. No vague attributions ("experts believe"). Name the source or delete.
7. No AI vocabulary: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant.
8. Say "is" or "has", not "serves as", "stands as", "boasts", "features".
9. No "not just X, but Y". State the point.
10. Don't force ideas into threes.
11. One name per thing. Repeat it.
12. No "from X to Y" unless X and Y sit on a real scale.
13. No em dashes, en dashes, or hyphens used as dashes, and no parentheses in their place. Use a period or a comma.
14. A colon goes before a list or an example, never mid-sentence as a connector.
15. Don't bold every proper noun or acronym.
16. No bold label and colon that restates its line ("**Performance:** Performance improved..."). A bold lead-in that ends in a period and adds new detail is fine.
17. Sentence case headings.
18. No decorative emojis.
19. Straight quotes.
20. No chatbot phrases ("I hope this helps!", "Let me know if...").
22. No praise or agreement openers. Respond directly.
23. Cut filler. "In order to" becomes "to". Delete "it is important to note that".
24. One hedge at most: "may".
25. No generic conclusions. State specific plans or facts.
26. No abstract metaphor nouns: substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel. Use the concrete word.
27. Say what it does, not how it feels. Name the mechanism or the number. Cut a sentence that could appear unchanged in another project's docs.
28. One idea per sentence. Split a sentence the reader has to reread.
29. Active voice. Name the actor unless it is unknown or doesn't matter.
30. Cut adverbs or use a stronger verb. Give the number.
31. Use the plain word: "use", not "utilize" or "leverage".
32. No metaphor, aphorism, personified code, or figurative verb where a literal phrase exists.
33. Write whole sentences with their articles and verbs. Spell out arrows and abbreviations.
