## 4. Test conditions (facts, not conclusions)

- **What was compared.** A = v3 (`main`). B = `next`, which is v3 plus changes N1–N12.
  The change list with IDs is in CHANGELOG.md under Unreleased.
- **Briefs.** Five briefs, picked because the changes should show in them: cli-tool,
  invoicing-dashboard, designer-portfolio, music-festival and habit-app. One run each,
  so 5 pairs, each shown twice with the sides swapped. That is a small sample.
- **A pages were reused** from the 2026-12-04 test (same v3 file, same builder setup,
  same prompt). Only the B pages were built for this test.
- **Builders.** Fresh Claude agents told to act as Claude Code in a folder holding
  only that version's files. This is not real `claude -p`.
- **One difference in setup.** B's folders also held a self-hosted monospace font
  (JetBrains Mono), because change N1 asks for one for code. A's folders had only the
  two project fonts.
- **One builder read outside its folder.** The B portfolio builder read the repo's
  root CLAUDE.md (v3) and says it followed its own folder's copy.
- **What screenshots can't show.** Loading and feedback states (N8), design tokens
  (N9) and motion effects (N12, animation only) appear only as code measures, or as
  their static frame.
