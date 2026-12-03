# Changelog

Newest first. Each version is a branch, `versions/vN`.

## Unreleased (on `next`, not tested yet)
- (nothing yet)

## Rollback: main is v3 again (2026-12-04)
- **Why:** the outside AI judged v4 a large regression. v3 won 14 of 16 comparisons
  overall, with 100% swap consistency, and the verdict was to roll back with high
  confidence.
- **Cause:** with the guidance in a separate skill, builders applied the direction
  workflow and the variety check less often.
- **What changed:** `CLAUDE.md` is back to the single v3 file and the skill is removed
  from `main`. `versions/v4` stays for reference.
- **Details:** `eval/RESULTS.md` and `eval/results/2026-12-04_v3_vs_v4/`.
- **Open candidates for the next version (untested):**
  - Allow monospace for code blocks and terminal commands only. In the test, a CLI
    page set its terminal commands in Host Grotesk because of the "no monospace" rule.
  - Require written direction and the variety check as output before any HTML.

## v4: split into hard rules + a skill
- **Why:** the single file had grown to 490 lines and loaded in every session, even
  for backend work. Long instruction files get followed less closely.
- **What changed:**
  - `CLAUDE.md` now holds only the hard rules (178 lines): typography, "never ship
    these", "always", and the final checklist.
  - Everything else moved to the `anti-slop-design` skill, which Claude opens only for
    UI work: workflow, direction, type and spacing values, color guidance, hero
    options, details, visuals, backgrounds, libraries, motion values and credits.
- **Check:** every rule, value, background and library from v3 is in one of the two
  files.
- **Status:** tested against v3 on 2026-12-04 and **rejected** (lost 2–14). See the rollback entry above.

## v3: backgrounds and component libraries
- Added the 22 background textures from the "22 Backgrounds to Make Designs Less Flat"
  reel, grouped into five families, with rules for when they fit.
- Added five component and effect libraries from the "5 Websites Every Vibe Coder Should
  Know" reel (React Bits, Watermelon UI, Kokonut UI, Apache ECharts, Anime.js), with
  rules for restyling them.
- Texture now counts as a deliberate choice rather than a banned trend: one family per
  site, taken from the product's world, used only where the moment is.
- **Status:** not tested with the outside judge.

## v2: fixes from the first before/after test
- **Problem in v1:** all three test pages used the same pale grey-green background, a
  split hero and a filled + outlined button pair. Agents also copied the file's
  example character words.
- **What changed:**
  - Removed the example character words and banned the generic ones.
  - Added a variety check, five hero options with no default, and the one-main-button
    rule.
  - Running text is 17px everywhere; dense UI can use 14–15px.
  - Icon gaps go from 8–10px to 8 or 12px, so they stay on the 4px grid.
  - Long pages need a second rich moment below the fold.
- **Tested (Claude-run, before the outside-judge kit existed):**
  - v1 vs no file: 38 → 2 rule failures.
  - v2: the three re-tested pages came out clearly different from each other.

## v1: first master file
- Combined the user's typography rules, two @murphmaxxing reels, unslop and Anthropic's
  frontend-design skill into one CLAUDE.md. (Not in the repo; v2 replaced it the same
  day.)
