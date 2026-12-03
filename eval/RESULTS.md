# Test results

One entry per before/after test. The verdict comes from the outside AI, not from Claude.

| Date | A (before) | B (after) | Briefs × runs | Judge | B overall win rate | Swap consistency | Rule failures A → B | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-04 | v3 | v4 | 8 × 1 | Outside AI (you ran it) | 12% (2 of 16) | 100% (8 of 8) | 5 → 1 | *pending: paste `decision_input.md` into the judge* |

## How to fill in a row
- The numbers come from `eval/runs/<run>/summary.md`.
- The **Verdict** column is the outside AI's answer to `decision_input.md`: `KEEP B`,
  `ROLL BACK TO A` or `KEEP B WITH CHANGES`.
- Paste its short reasoning under the table, with the date.

## 2026-12-04: v3 vs v4

Files: `eval/results/2026-12-04_v3_vs_v4/` (summary, judge answers, key, checks, first-screen sheet).
Built by agents imitating Claude Code, not by `claude -p`; see the decision input for details.

Verdict: *pending*
