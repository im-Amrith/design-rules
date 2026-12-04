# Changelog

Newest first. Each version is a branch, `versions/vN`.

## Unreleased (on `next`, not tested yet)

| ID | Change | Status | Briefs that show it |
| --- | --- | --- | --- |
| N3 | Filler banned: empty badges, redundant labels, embellishments | UNCLEAR on 2026-12-05 (lost 2–4, judge answers echoed the overall pick) | bike-shop, habit-app, restaurant |
| N4 | Main feature gets the most space; main button is the most emphasized element | UNCLEAR on 2026-12-05 (lost 4–6, same echo) | habit-app, tea-product |
| N7 | Optical alignment: icons, play buttons, quotes | UNCLEAR on 2026-12-05 (2–2) | habit-app, invoicing-dashboard |
| N13 | The signature detail stays small, is attached to a real element, and never crowds the main content or floats as a callout | New, from the 2026-12-05 judge's "changes to make" | invoicing-dashboard, designer-portfolio |

Parked on branch `parked/n10-n12`, not on `next`: N10 (more tools), N11 (limits for
Aceternity/Magic UI, 3D and Lenis) and N12 (signature effects). The 2026-12-05 verdict
was DROP / UNCLEAR: they lost the showpiece question 0–4 and encouraged distracting
props. Test them on their own before bringing any back.

## v5: v3 plus six tested changes (2026-12-05)
- **Outside judge's verdict:** KEEP B WITH CHANGES, medium confidence. Six changes kept:
  - **N1:** monospace only for code, commands, paths and keyboard input. Won the code
    question 2–0; 0 → 65 code elements set in mono.
  - **N2:** write the direction, token plan and variety check before any code.
  - **N5:** `text-wrap: balance`, no one-word last lines. 7 → 0 stranded headline
    words.
  - **N6:** every text role passes contrast. 36 → 0 text elements below the minimum.
  - **N8:** loading, saving and error states, with feedback where the action
    happened. 3 → 17 signals in the code.
  - **N9:** design tokens as CSS custom properties, named by role. 94 → 304 tokens;
    68 → 7 raw hex values.
- **Overall result:** B lost 4–6 overall, with 100% swap consistency, and rule
  failures fell from 10 to 4. The losses came from heavy-handed signature details,
  which N13 on `next` addresses.
- **Details:** `eval/results/2026-12-05_next_vs_v3/`.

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
