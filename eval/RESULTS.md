# Test results

One entry per before/after test. The verdict comes from the outside AI, not from Claude.

| Date | A (before) | B (after) | Briefs × runs | Judge | B overall win rate | Swap consistency | Rule failures A → B | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| (none yet) | | | | | | | | |

## How to fill in a row
- The numbers come from `eval/runs/<run>/summary.md`.
- The **Verdict** column is the outside AI's answer to `decision_input.md`: `KEEP B`,
  `ROLL BACK TO A` or `KEEP B WITH CHANGES`.
- Paste its short reasoning under the table, with the date.
