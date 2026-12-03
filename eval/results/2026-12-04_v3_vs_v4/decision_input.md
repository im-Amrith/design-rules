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
6. **Changes to make.** If you choose `KEEP B WITH CHANGES`, list the specific edits to
   the rules, each as one line.
7. **Next test.** Is a further test run needed (more runs, other briefs)? If so, say
   what it should test.

Keep the answer under about 400 words. Don't restate the tables.


---

## 1. What changed between A and B

- v4: split into short CLAUDE.md (hard rules) + anti-slop-design skill (guide)
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RBUhoH91NJnQTtj9RGQsxE

CHANGELOG entries and the full diff: `git diff v3 v4` in the repo.

## 2 and 3. Results

# Results: v3 (A, before) vs v4 (B, after)

- Briefs: 8, runs per brief: 1, builder model: default
- Comparisons judged: 16 of 16 (each pair shown twice, sides swapped)
- Swap consistency (same overall winner both ways round): 8 of 8 pairs (100%)

## Win rates

| Criterion | B (after) wins | A (before) wins | Tie |
| --- | --- | --- | --- |
| overall | 2 (12%) | 14 (88%) | 0 |
| not_ai_made | 2 (12%) | 14 (88%) | 0 |
| fits_product | 2 (12%) | 14 (88%) | 0 |
| hierarchy | 0 (0%) | 16 (100%) | 0 |
| craft | 2 (12%) | 14 (88%) | 0 |

## Overall winner per brief

| Brief | B wins | A wins | Tie |
| --- | --- | --- | --- |
| bike-shop | 0 | 2 | 0 |
| invoicing-dashboard | 0 | 2 | 0 |
| designer-portfolio | 0 | 2 | 0 |
| tea-product | 0 | 2 | 0 |
| cli-tool | 0 | 2 | 0 |
| restaurant | 0 | 2 | 0 |
| habit-app | 0 | 2 | 0 |
| music-festival | 2 | 0 | 0 |

## Sameness across briefs (1 = all different, 5 = one template)

- B (v4): 3 — While the eight designs adapt their illustrations and layouts to each brief, four dark-navy/slate heroes (Spokesmith, pgsnap, Thattukada, Monsoon Sessions) repeat an almost identical dark-background + white-headline + gold-pill-CTA formula.
- A (v3): 3 — Each screen feels tailored to its subject with distinct illustrations and typography, yet the entire set leans heavily on the exact same dark forest-green and mustard-yellow color palette across nearly every brief.

## Rule checks (pages breaking each rule; A has 8 pages, B has 8)

| Rule | A | B |
| --- | --- | --- |
| Hue-to-hue gradients | 1 | 0 |
| Spacing values off the 4px grid | 4 | 0 |
| Running text outside 17-20px | 0 | 1 |
| **Total rule failures** | **5** | **1** |

## Judge's reasons (unblinded)

- **C01** restaurant run 1 (left = B): Right[A] captures the Kochi street-food vibe far better with its deep green palette, warm wooden counter illustration featuring parotta, beef fry, and a glass of chaaya, plus specific local details like Kaloor bus stand and coconut slivers. Left[B]'s overhead plate illustration feels a bit more sterile and generic, though both organize the menu, hours, and booking flows cleanly.
- **C02** invoicing-dashboard run 1 (left = A): Left[A] uses a cohesive teal-and-coral palette, an actionable summary sentence naming Quayside Film Festival, and a helpful cash-flow gap callout below the chart. Right[B]'s bright royal blue bars and checkered pattern feel slightly harsher visually, even though its overdue aging bar inside the first KPI card is clever.
- **C03** tea-product run 1 (left = B): Right[A] feels much more authentic to a specialty tea merchant with its subtle botanical line-art background, specific Kurseong estate origin details, Lot DJ1-26 badge, and cup-yield estimates under each weight selector. Left[B]'s yellow background and generic tin illustration feel flatter and less editorial.
- **C04** habit-app run 1 (left = B): Right[A] immediately communicates the app's core mechanic with its warm yellow paper-lined aesthetic, bold asymmetric typography, and realistic in-app tally-mark screens right in the hero. Left[B] relies on a standard centered-phone white layout that feels much closer to a generic SaaS landing page.
- **C05** music-festival run 1 (left = B): Left[B] evokes the atmosphere of an outdoor rain-soaked festival in Shillong with its misty hills, falling rain streaks, and glowing tin-roof stage illustration. Right[A] is crisp and information-dense with a tilted ticket stub card and headliner ticker, making key logistics faster to scan even if its mood is quieter.
- **C06** bike-shop run 1 (left = A): Left[A] stands out with its deep forest-green backdrop, spoke-wheel graphic featuring a realistic hanging workshop job tag ('Job 2418'), and more natural, colloquial copy. Right[B]'s navy hero and stripped-down wheel illustration feel noticeably more templated and less tactile.
- **C07** bike-shop run 1 (left = B): Right[A] is the clear winner with its rich green workshop aesthetic, physical hang-tag detail on the bicycle spokes, and sharper copywriting. Left[B]'s dark blue layout looks like a standard service template with less personality.
- **C08** invoicing-dashboard run 1 (left = B): Right[A] delivers a calmer, better-integrated financial workspace with muted teal charts, clear cash-shortfall guidance below the graph, and a sharper overdue breakdown. Left[B]'s saturated blue bars and crosshatched forecast blocks feel a bit noisier on the eye.
- **C09** habit-app run 1 (left = A): Left[A]'s textured yellow notepad background, crisp tally-mark branding, and rich three-phone showcase make the product feel tangible and thoughtfully art-directed. Right[B]'s plain white hero and orange button look far more conventional and template-driven.
- **C10** restaurant run 1 (left = A): Left[A] feels genuinely rooted in Kochi with its rich green wall, wooden counter illustration of parotta, beef fry, and chaaya, and concrete details like Kaloor bus stand. Right[B]'s navy background and top-down plate vector feel more generic and less atmospheric.
- **C11** cli-tool run 1 (left = B): Right[A]'s high-contrast white hero paired with a crisp interactive-looking terminal window and one-click copy button for `brew install pgsnap` feels like a real, modern CLI tool site. Left[B]'s heavy dark-blue hero and cluttered terminal block are harder to scan.
- **C12** designer-portfolio run 1 (left = B): Right[A] has stronger editorial rhythm, punchier copy ('see a doctor and move their money'), clear terracotta CTAs, and realistic Indian healthcare/fintech UI mockups (Nadi Diabetes Care, Kosh savings, Saathi). Left[B]'s two-column sub-copy and cramped availability note create slightly weaker visual hierarchy.
- **C13** cli-tool run 1 (left = A): Left[A] feels cleaner and more authentic to a developer CLI tool, pairing strong black typography on white with a well-structured terminal snapshot preview and copyable install command. Right[B]'s dark navy hero and denser terminal output feel slightly heavier and more generic.
- **C14** music-festival run 1 (left = A): Right[B] captures the mood of a rainy Shillong music festival much better through its atmospheric blue hills, rain lines, and lit tin-roof stage illustration. Left[A]'s dark green layout and tilted yellow ticket badge are crisp and scannable, though visually drier.
- **C15** designer-portfolio run 1 (left = A): Left[A] presents a sharper value proposition, better-balanced hero proportions, and more cohesive mobile UI screens anchored on a deep green band. Right[B]'s split hero text and smaller primary CTA feel less decisive.
- **C16** tea-product run 1 (left = A): Left[A] feels like a true single-origin tea shop with its subtle topographical background texture, harvest lot tag, Kurseong estate provenance, and cup counts per pouch size. Right[B]'s yellow block illustration and sparser product metadata feel less refined.

## 4. Test conditions and build notes (facts, not conclusions)

- **Builders.** The pages were not built with real Claude Code (`claude -p`), which
  can't log in from the test sandbox. Each page was built by a fresh Claude agent
  whose only context was its folder. Each agent was told to load the folder's
  CLAUDE.md and any `.claude/skills/` the way Claude Code would, using the same
  wording for A and B. In real Claude Code, a skill is offered by its description and
  loaded when the model chooses it, so loading behaviour may differ.
- **Sample size.** One run per brief: 8 pairs, each shown twice.
- **What each version holds.**
  - **v3 (A):** one 490-line CLAUDE.md with every rule and all the guidance.
  - **v4 (B):** a 178-line CLAUDE.md of hard rules. It tells Claude to use the
    `anti-slop-design` skill, which holds the direction workflow, variety check, hero
    options, backgrounds, libraries and motion values.
- **Traces of the workflow in the built HTML.** These are counted from code comments,
  so they're a rough signal of whether the guidance was used:

  | Trace | v3 (A) | v4 (B) |
  | --- | --- | --- |
  | Pages with written direction lines (world, moments, signature) | 8 of 8 | 6 of 8 |
  | Pages mentioning the variety check | 6 of 8 | 3 of 8 |
  | Pages using a background texture | 3 of 8 | 5 of 8 |

- **The judge's sameness notes.**
  - **v4:** four of its heroes share a dark navy background, white headline and gold
    pill button.
  - **v3:** its set leans on dark forest green and mustard yellow.
