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
