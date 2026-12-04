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


---

## 1. What changed between A and B

- Merge branch 'main' into next

- Test kit: reuse baseline pages, per-change judge questions and code checks
- generate.py --reuse-a copies the A pages from an earlier run (same A version and
  builder), so only the new version is built.
- A run's changes.json lists extra blind questions per change ID (printed on each
  comparison page) and code metrics per change. score.py reports both per change.
- New checks: monospace outside code, headings ending in one stranded word, text
  below contrast minimum (skips text over images), text-wrap balance, a written
  direction, loading and feedback signals, CSS tokens, raw hex outside tokens.
- The decision prompt now asks for KEEP / DROP / UNCLEAR per change ID.
- Adds JetBrains Mono to eval/fonts for code blocks (N1).

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RBUhoH91NJnQTtj9RGQsxE

- next: add N12 signature effects from the portfolio-components reel (untested)
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RBUhoH91NJnQTtj9RGQsxE

- next: add N1-N11 from two reels and the v3-vs-v4 test (untested)
N1 mono for code only; N2 write direction before code; N3 filler; N4 main feature
and CTA emphasis; N5 headline wrapping; N6 contrast for all text; N7 optical
alignment; N8 loading and feedback states; N9 design tokens; N10 more tools;
N11 limits for Aceternity/Magic UI, 3D/WebGL and Lenis.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RBUhoH91NJnQTtj9RGQsxE

- Workflow: batch reels on 'next', evaluate only on request, with per-change questions
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RBUhoH91NJnQTtj9RGQsxE

- README: credits live in CLAUDE.md
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RBUhoH91NJnQTtj9RGQsxE

- Roll back main to v3 after outside judge rejected v4 (lost 2-14)
Record the verdict in eval/RESULTS.md and CHANGELOG.md, remove the skill from main,
and update the README for the single-file setup. versions/v4 stays for reference.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RBUhoH91NJnQTtj9RGQsxE

- Record first test: v3 vs v4 (judge answers, unblinded summary, decision input)
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RBUhoH91NJnQTtj9RGQsxE

- Versions live in versions/vN branches; test kit resolves v4, versions/v4 or origin refs
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RBUhoH91NJnQTtj9RGQsxE

- Add test kit (eval/), README, CHANGELOG, REELS log and results log
The test kit builds pages with two versions of the rules using Claude Code, takes
screenshots, runs the rule checker, and makes a blinded before/after packet for an
outside AI to judge. score.py unblinds the answers and writes the input for the
outside AI's keep / roll back decision.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RBUhoH91NJnQTtj9RGQsxE

- v4: split into short CLAUDE.md (hard rules) + anti-slop-design skill (guide)
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RBUhoH91NJnQTtj9RGQsxE

CHANGELOG entries and the full diff: `git diff v3 next` in the repo.

## 2 and 3. Results

# Results: v3 (A, before) vs next (B, after)

- Briefs: 5, runs per brief: 1, builder model: default
- Comparisons judged: 10 of 10 (each pair shown twice, sides swapped)
- Swap consistency (same overall winner both ways round): 5 of 5 pairs (100%)

## Win rates

| Criterion | B (after) wins | A (before) wins | Tie |
| --- | --- | --- | --- |
| overall | 4 (40%) | 6 (60%) | 0 |
| not_ai_made | 4 (40%) | 6 (60%) | 0 |
| fits_product | 4 (40%) | 6 (60%) | 0 |
| hierarchy | 4 (40%) | 6 (60%) | 0 |
| craft | 4 (40%) | 6 (60%) | 0 |

## Overall winner per brief

| Brief | B wins | A wins | Tie |
| --- | --- | --- | --- |
| invoicing-dashboard | 0 | 2 | 0 |
| designer-portfolio | 0 | 2 | 0 |
| cli-tool | 2 | 0 | 0 |
| habit-app | 2 | 0 | 0 |
| music-festival | 0 | 2 | 0 |

## Sameness across briefs (1 = all different, 5 = one template)

- B (next): 2 — Each of the five screens uses a distinct visual metaphor and color palette tailored to its domain—from lined notebook paper with red buttons for Tally to a blue ticket card for Ledgerly and a misty dark-green landscape for Monsoon Sessions.
- A (v3): 2 — The five screens vary meaningfully in layout, color, and art direction—pairing warm yellow textures for Tally, dark forest green for Meera Iyer and Monsoon Sessions, crisp white/blue for pgsnap, and muted teal for Ledgerly.

## Rule checks (pages breaking each rule; A has 5 pages, B has 5)

| Rule | A | B |
| --- | --- | --- |
| Monospace outside code | 0 | 1 |
| Spacing values off the 4px grid | 3 | 3 |
| Headings ending in one stranded word | 3 | 0 |
| Text below contrast minimum | 4 | 0 |
| **Total rule failures** | **10** | **4** |

## Judge's reasons (unblinded)

- **C01** music-festival run 1 (left = A): Left[A] feels richer and more bespoke for an indie festival, pairing an expressive four-line headline with a tilted yellow ticket stub card and an immediate headliner ticker ('Kyrdem Lane', 'Mist Parade'). Right[B]'s misty pine-hill illustration is atmospheric, though its hero feels sparser and its 'Monsoon Sessions 2027' title wraps awkwardly on mobile.
- **C02** invoicing-dashboard run 1 (left = B): Right[A] reads like a mature, calm studio finance dashboard with an actionable summary sentence naming Quayside Film Festival, a stacked studio-cost benchmark chart, and a helpful cash-shortfall callout below. Left[B]'s giant royal-blue ticket card with perforated notches dominates the layout awkwardly and puts overdue money as a red bar inside the weekly cash-inflow chart.
- **C03** cli-tool run 1 (left = B): Left[B] presents a crisp, realistic developer CLI landing page with a high-contrast terminal window showing a real migration error (`column "customer_id" of relation "orders" does not exist`), a live snapshot list, and a clean one-click copyable `brew install pgsnap` box. Right[A]'s dark navy lower block and split terminal columns feel heavier and slightly less scannable.
- **C04** cli-tool run 1 (left = A): Right[B]'s high-contrast white hero paired with a realistic terminal session demonstrating `pgsnap save` and `pgsnap restore` after a failed `npm run migrate` feels sharper and more authentic to a CLI tool. Left[A]'s dark navy bottom band and boxed snapshot list feel denser and slightly less legible.
- **C05** designer-portfolio run 1 (left = A): Left[A] anchors its mobile app screens on a rich dark-green footer band with balanced staggered phone heights and warm terracotta CTAs, giving the hero a cohesive editorial finish. Right[B]'s three phones sit loosely over a thin grey strip with a floating yellow annotation tag ('56 px tall, one action') that feels a bit disjointed.
- **C06** habit-app run 1 (left = B): Left[B]'s ruled-notebook paper texture with a red margin line and a hand-drawn pencil sketching tally marks directly embodies the app's physical metaphor, while showing clear pricing (`Free to use. Pro is Rs 199 a month.`) right under the download buttons. Right[A]'s mustard-yellow background is bold and warm, though it omits the pricing note in the hero.
- **C07** designer-portfolio run 1 (left = B): Right[A] has stronger visual grounding and polish, anchoring the staggered mobile screens (`Nadi Diabetes Care`, `Kosh savings`, `Saathi`) on a deep forest-green band with crisp terracotta CTAs. Left[B]'s copy is vivid, but the phones float over a pale grey bar with an awkward yellow callout pill.
- **C08** invoicing-dashboard run 1 (left = A): Left[A] is far cleaner and better structured for a design studio dashboard, featuring a calm teal-and-coral palette, an informative top summary calling out Quayside Film Festival, and a helpful cash-gap insight beneath the chart. Right[B]'s oversized blue perforated ticket card feels gimmicky and crowds the chart area.
- **C09** music-festival run 1 (left = B): Right[A] feels much more editorial and festival-specific, featuring an expressive four-line headline, a tilted yellow ticket badge, and a prominent headliner strip right in the hero. Left[B]'s pine-hill silhouette is moody, but its hero feels under-populated and its mobile title wraps onto three uneven lines.
- **C10** habit-app run 1 (left = A): Right[B] stands out with its lined notebook paper background, pencil-and-tally illustration, and transparent `Free to use. Pro is Rs 199 a month.` line directly beneath the red store buttons. Left[A]'s yellow textured hero is cohesive and legible, though slightly less clever in connecting the physical tally metaphor to the UI.

## Per change: judge's extra questions (blind)

| Change | Question | B (after) wins | A (before) wins | Tie |
| --- | --- | --- | --- | --- |
| N1 | Code | 2 | 0 | 0 |
| N5 | Headline wrapping | 2 | 6 | 2 |
| N3 | Filler | 2 | 4 | 4 |
| N4 | Emphasis | 4 | 6 | 0 |
| N6 | Text contrast | 4 | 4 | 2 |
| N7 | Optical alignment | 2 | 2 | 0 |
| N10, N11, N12 | Showpiece | 0 | 4 | 0 |

## Per change: measured in the code (totals across pages)

| Change | Measure | Better if | A (before) | B (after) |
| --- | --- | --- | --- | --- |
| N1 | Monospace text outside code, pre and kbd | lower | 0 | 5 |
| N1 | Code elements set in monospace | higher | 0 | 65 |
| N2 | Pages without a written direction in the file | lower | 0 | 0 |
| N5 | Headings ending in one stranded word (desktop) | lower | 7 | 0 |
| N5 | Pages without text-wrap: balance | lower | 5 | 0 |
| N6 | Text elements below 4.5:1 (3:1 at 24px and up) | lower | 36 | 0 |
| N8 | Loading, saving and feedback signals in the code | higher | 3 | 17 |
| N9 | CSS custom properties defined | higher | 94 | 304 |
| N9 | Raw hex colors used outside token definitions | lower | 68 | 7 |

Not visible in screenshots:
- N2: Writing the direction first is a process change; it is checked by the 'written direction' metric.
- N8: Loading and feedback states need interaction, which screenshots don't show; checked by code signals only.
- N9: Tokens are internal code structure; checked by code metrics only.
- N12: The effects are motion; screenshots show only their static frame.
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

## 5. Observations about the judging (facts, not conclusions)

- **The extra answers follow the overall pick.** In 42 of 50 extra answers, the judge
  picked the same side as its overall winner for that page. So the extra questions may
  partly repeat the overall impression rather than isolate each change.
- **Where the judge and the code measures disagree:**

  | Change | Judge's extra question (B vs A) | Code measure (A, before → B, after) |
  | --- | --- | --- |
  | N5 headline wrapping | B lost, 2–6 | Headings ending in one stranded word: 7 → 0; pages using `text-wrap: balance`: 0 → 5 |
  | N6 text contrast | Even, 4–4 | Text elements below the contrast minimum: 36 → 0 |
  | N3 filler | B lost, 2–4 | (no code measure) |

- **N1 "monospace outside code".** The measure counted 5 elements on B's cli-tool page.
  They are a terminal window title (`~/code/shop-api`) and snapshot names inside the
  terminal mock-up, set in mono but not marked up as `code` or `pre`. N1 allows
  terminal content and file paths.
- **What the judge said about B's three losses:**
  - **invoicing-dashboard:** "giant royal-blue ticket card with perforated notches
    dominates the layout awkwardly" / "feels gimmicky and crowds the chart area". This
    is B's signature detail (the invoice-stub panel).
  - **designer-portfolio:** "phones float over a pale grey bar with an awkward yellow
    callout pill". This is B's signature detail (spec-label callouts).
  - **music-festival:** B's "hero feels sparser" and its "title wraps awkwardly on
    mobile".
