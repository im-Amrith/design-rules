# Changelog

Newest first. Each version is a branch, `versions/vN`.

## Unreleased (on `next`, not tested yet)

Each change has an ID, which also appears next to it in `CLAUDE.md`, plus what it
should improve and the briefs where it should show.

| ID | Change | Source | Should improve | Briefs that show it |
| --- | --- | --- | --- | --- |
| N1 | Monospace allowed only for code, commands, paths and keyboard input | v3 vs v4 test, unslop reel #4 | Developer pages look real; mono stays out of labels and numbers | cli-tool |
| N2 | Direction, token plan and variety check written out before any code, even under "just build it" | Outside judge's advice | Consistency and fit; fewer generic looks | all |
| N3 | Filler banned: empty badges, redundant labels, embellishments | unslop reel #1, #2, #13 | Less template feel | bike-shop, habit-app |
| N4 | Main feature gets the most space; main button is the most emphasized element | unslop reel #6, #7, #10 | Hierarchy | habit-app, tea-product |
| N5 | `text-wrap: balance`, no one-word last lines | unslop reel #16 | Craft | all |
| N6 | Every text role passes contrast, muted included | unslop reel #15 | Readability | invoicing-dashboard |
| N7 | Optical alignment: icons, play buttons, quotes | unslop reel #17 | Craft | habit-app |
| N8 | Loading, saving and error states; feedback where the action happened | unslop reel #19, #20 | Apps feel finished | invoicing-dashboard, tea-product |
| N9 | Design tokens as CSS custom properties, named by role | unslop reel #5 | Consistency | invoicing-dashboard |
| N10 | 14 more tools by job (GSAP, Motion, Rive, Lottie, Three.js, R3F, Spline, PixiJS, Lenis, shadcn/ui and others) | tools reel | Richer hero moments | music-festival, bike-shop |
| N12 | 10 signature effects (dot matrix reveal, liquid distortion, particle morph, record wall, rift transition, floral scramble, grid collage, book flip, warped grid, walkthrough zoom) with rules: one per site, real content, matched to the world | effects reel | Richer moments on creative pages | designer-portfolio, music-festival |
| N11 | Limits for Aceternity/Magic UI, 3D/WebGL/shaders and Lenis smooth scroll | tools reel (conflicts with the bans in Section 3) | Keeps new tools from bringing slop back | music-festival, bike-shop |

**Conflicts resolved:**
- Lenis smooth scroll is allowed only on long story pages; parallax stays banned.
- Aceternity and Magic UI are allowed for structural pieces only, because their
  showcase effects (beams, sparkles, glows, gradient text) are banned tells.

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
