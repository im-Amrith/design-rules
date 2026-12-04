# Decision prompt (paste into Gemini or ChatGPT after score.py has run)

You are reviewing a change to a set of design rules that an AI coding assistant
(Claude) follows when it builds websites. The rules live in a `CLAUDE.md` file (hard
rules, read every session) and an `anti-slop-design` skill (a design guide, read when
designing).

Version **A** is the current version and **B** is the proposed one. Both were used to
build the same test briefs. The designs were then judged blind in pairs, with each
pair shown twice with the sides swapped. A script also checked every page against the
measurable rules.

Below this prompt you will find:
1. **What changed** between A and B: the change notes, and the diff if included.
2. **Judge results**: the win rates per criterion, how consistent the judge was when
   sides were swapped, the sameness scores, and the per-brief results.
3. **Rule-check results**: the number of pages breaking each measurable rule, A vs B.

## Your task

Decide whether to **keep B**, **keep A** (roll back), or **keep B with changes**.

Work through it in this order:

1. **Size of the improvement.** Is B's advantage on *overall* and *not_ai_made* larger
   than the noise? Treat a result as weak if:
   - the swapped-pair consistency is low (below about 70%);
   - there are fewer than about 10 comparisons;
   - the win rate is within roughly 40–60%.
2. **Regressions.** Did B get worse anywhere: a criterion, a brief type, sameness, or
   any rule check? A change that helps landing pages but hurts dashboards matters.
3. **Rule failures.** Did B introduce new rule failures? Those are bugs in the rules or
   in how they're followed.
4. **Does the result follow from the change?** Given what changed, do the results make
   sense? Flag anything surprising.
5. **Verdict.** Give `KEEP B`, `ROLL BACK TO A` or `KEEP B WITH CHANGES`. Add a
   confidence (low, medium or high) and the 3–5 sentences that matter most.
6. **Per change.** If the input has per-change tables (change IDs such as N1, N2, …),
   give each change ID one line: `KEEP`, `DROP` or `UNCLEAR`, with the reason. Base it
   on that change's extra questions and measured signals, not on the overall result
   alone. A change can be worth keeping even if B lost overall, and the reverse.
   Name any changes that should be isolated in a small follow-up test (`UNCLEAR`, or
   suspected of dragging the rest down).
7. **Changes to make.** If you choose `KEEP B WITH CHANGES`, list the specific edits to
   the rules, each as one line.
8. **Next test.** Is a further test run needed (more runs, other briefs)? If so, say
   what it should test.

Keep the answer under about 500 words. Don't restate the tables.
