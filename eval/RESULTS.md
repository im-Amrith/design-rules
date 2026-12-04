# Test results

One entry per before/after test. The verdict comes from the outside AI, not from Claude.

| Date | A (before) | B (after) | Briefs × runs | Judge | B overall win rate | Swap consistency | Rule failures A → B | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-04 | v3 | v4 | 8 × 1 | Outside AI (you ran it) | 12% (2 of 16) | 100% (8 of 8) | 5 → 1 | **ROLL BACK TO A** (high confidence) |
| 2026-12-05 | v3 | next (N1–N12) | 5 × 1 (A reused) | Outside AI (you ran it) | 40% (4 of 10) | 100% (5 of 5) | 10 → 4 | *pending* |

## How to fill in a row
- The numbers come from `eval/runs/<run>/summary.md`.
- The **Verdict** column is the outside AI's answer to `decision_input.md`: `KEEP B`,
  `ROLL BACK TO A` or `KEEP B WITH CHANGES`.
- Paste its short reasoning under the table, with the date.

## 2026-12-04: v3 vs v4

Files: `eval/results/2026-12-04_v3_vs_v4/` (summary, judge answers, key, checks, first-screen sheet).
Built by agents imitating Claude Code, not by `claude -p`; see the decision input for details.

Verdict from the outside AI: **ROLL BACK TO A (v3)**, high confidence.

- **Size:** A beat B 14–2 on overall, not_ai_made, fits_product and craft, and 16–0 on
  hierarchy, with 100% swap consistency. That is well outside noise. B won only the
  music festival brief.
- **Cause:** moving the direction workflow, hero options and variety check into a
  skill diluted how often they were applied. Written direction dropped from 8/8 to
  6/8 pages, and the variety check from 6/8 to 3/8. B fell back on a generic navy,
  white and gold-pill look.
- **Trade-off:** B had fewer rule failures (1 vs 5), but stricter compliance came at
  the cost of design quality.
- **Advice:** keep v3 as the baseline. If modularising again, require written
  direction and the variety check before any HTML. Test with 2 runs per brief, in an
  environment that loads skills the way real Claude Code does.

Action taken: `main` restored to v3 (single CLAUDE.md, skill removed). `versions/v4`
is kept for reference.

## 2026-12-05: next (N1–N12) vs v3

Files: `eval/results/2026-12-05_next_vs_v3/`. The first test with per-change questions and code measures.

Verdict: *pending*
