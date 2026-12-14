# No AI slop eval

Use this after the rewrite. Answer each check with pass or fail. If any check fails, fix the draft before returning it.

For detect requests, make sure the response names each pattern found with a quoted line and a short fix, without rewriting the draft.

## Editing principles

1. Does the edit preserve the user's point without adding claims, examples, stats, quotes, or opinions?
2. Does it preserve the writer's distinctive vocabulary, cadence, bluntness, humor, uncertainty, digressions, and level of polish?
3. Does it leave strong human sentences alone instead of rewriting them for consistency or making every paragraph equally tidy?
4. Is the amount of cutting proportional to the actual slop, with no aggressive compression that strips out character?
5. Does the draft lead with what the reader needs while keeping personal setup that adds context, tension, or character?
6. Are points front-loaded where that improves clarity without forcing every unit into the same structure?
7. Do sentences earn their place, with concrete facts, protected details, and direct verbs where the draft supports them?
8. Does every generic sentence pass the portability test, or was it cut or made specific to this subject?
9. Does the draft use active voice with human subjects where possible?
10. Does the edit keep useful edge and preserve structure unless the structure was hurting the piece?
11. Are genuinely tangled sentences fixed while clear spoken cadence, fragments, and changes in pace remain intact?
12. Does every first-person pronoun match the source draft's pattern, with no plural forms introduced when the source speaks in singular first person?

## Words to cut

1. Are banned words, filler phrases, often-empty adverbs, and inflated claims removed unless quoted as examples?

## Patterns to cut

1. Are binary contrasts, negative listings, rhetorical setups, and throat-clearing openers removed?
2. Are faux-insight setups, colon reveals, superficial analysis, fake-strong verbs, synonym cycling, dramatic fragments, and robotic rhythm fixed?
3. Are importance puffery and weasel attribution replaced with plain facts and named sources, or flagged for the user when no source exists?
4. Is interpretive metadiscourse removed, including authorial metacommentary, boundary-flagging qualifiers, reader guidance, emphasis markers, and redundant glossing?
5. Are fake-profound kicker lines deleted instead of rewritten into better metaphors?
6. Are summary-recap endings cut so the piece ends on a concrete point, takeaway, or next action?
7. Is formatting slop removed: Emoji headings, decorative bold, bullets that should be prose, headers over tiny sections?
8. Are colons sentence case unless grammar, a proper noun, a title, or code requires otherwise?
9. Are em dashes used sparingly: Usually none in short copy, and only 1-2 in longer drafts when they clearly help?

## Mechanical passes

Run these searches on the edited draft before the final read. Any hit fails the draft until fixed or clearly quoted as an example of the pattern. Listings inside this section count as quoted examples. Exact patterns: `\b(we|our|ours|us|ourselves|let's)\b`, `\b(I|my|me|mine|myself)\b`, and `\b(want to mark|want to be clear|to be precise|let me be clear|put it plainly|say it plainly|plainly put)\b`, case-insensitive as whole words subject to the exclusions in item 1.

1. Plural editorial first-person pronouns (we, our, ours, us, ourselves, let's) when the source draft uses singular first person throughout. Search case-insensitively as whole words, except search us in lowercase or sentence-initial Us, and exclude all-caps US, roman numerals, and code identifiers by eye. When the source draft uses plural first person throughout, search whole-word singular forms (I, my, me, mine, myself) and switch strays to the draft pattern, adjusting verb agreement. Mixed-pattern sources, direct quotations, and accurate team reference are exempt.
2. First-person announcement clauses: I want to mark, I want to be clear, to be precise here, let me be clear, put it plainly, say it plainly, plainly put. Judge remaining hits in context instead of treating the search alone as a verdict.
3. Banned outright words from `SKILL.md` under Words to cut. Often-empty adverbs and phrases kept under the SKILL.md voice exceptions pass this search.

## Final read

1. Does the draft avoid robotic symmetry, repeated sentence shapes, and stacked punchy fragments?
2. Would the writer recognize the edited draft as their own voice?
3. Would the edited draft sound natural if read to a sharp colleague?
4. Does the final output include the full edited draft and a short **What changed** section?
5. For detect requests, does the response name each pattern with a quoted line and a short fix, without rewriting, scoring, or claiming AI authorship?
