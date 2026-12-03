# CLAUDE.md: Web design rules

These are the hard rules for every screen in this project. For how to design (finding a
direction, hero options, backgrounds, libraries, motion values), use the
**anti-slop-design** skill.

**Which rule wins:**
1. What I ask for in the current chat or brief.
2. The **Typography** section of this file.
3. The rest of this file.
4. The anti-slop-design skill.

The one-sentence version: **keep the chrome quiet, and put all the richness into one
or two moments that only this product could have.**

---

## Before building or redesigning any UI

1. Use the **anti-slop-design** skill. Write the five direction lines and a token plan,
   and do the variety check.
2. Show me the direction and plan, and wait for my answer before building, unless
   I've said to just build it.
3. Before finishing, go through the final checklist at the bottom of this file.

---

## Typography

### Fonts for this project
- **Headings:** Funnel Display, weight 600, `letter-spacing: -0.02em`.
- **Body text:** Host Grotesk, 17px, `line-height: 1.5`, at most 75 characters per
  line (`max-width: 75ch`). This applies to all running text (paragraphs, descriptions,
  intros) on every kind of page.
- **Dense app UI** (table cells, sidebar items, form labels, chart labels, meta) can go
  down to 14–15px in Host Grotesk. Nothing goes below 13px.
- Use these two families only.
- If this section has no fonts named, propose five heading + body pairings with a
  one-line reason each, and wait for me to choose.

### Never use
Inter, Geist, Roboto, Arial, Space Grotesk, Sora, Instrument Serif, Fraunces,
Bricolage Grotesque, Newsreader or `system-ui`.

### Rules
- Never set one word or phrase of a heading in a serif italic, or in a different color
  or weight. No italic for emphasis anywhere.
- No monospace for numbers, dates or labels. Use `font-variant-numeric: tabular-nums`.
- Use one number format across the screen.
- No uppercase label (eyebrow) above headings, and no tiny tracked ALL CAPS labels
  anywhere. Use sentence case.
- No 01 / 02 / 03 numbering unless the content really is a sequence of steps.
- No middle dots between metadata, no `WORD — fragment` labels, and no arrow (→) after
  links or buttons.
- No headings at 700 to 900. Hierarchy comes from size and color.
- Only large display text gets negative letter-spacing.

### Loading fonts
Self-host the font files with `@font-face` or the framework's font loader. Never link
to `fonts.googleapis.com`.

---

## Never ship these

Each of these is allowed only if the brief explicitly asks for it.

**Looks**
- Purple gradients: violet to blue, pink to purple.
- Cream + terracotta with a serif headline.
- Near-black + one neon accent.
- The broadsheet look: hairlines everywhere and zero radius.
- The SaaS card kit: identical rounded cards with the same soft shadow.
- Serif headline + grotesk body.
- By default, without a reason:
  - a pale grey-green or grey-blue ground;
  - a text-left / picture-right hero;
  - a filled + outlined button pair.

**Surfaces**
- Gradient text.
- Colored glows and colored shadows.
- Blurred color blobs behind content.
- Glossy 3D orbs, nebulas, floating cubes, robots, circuit lines.
- Neon borders.
- Every element highlighted.

**Components**
- Emoji in the interface, including ✨ for AI.
- A pill badge above the headline.
- Icons in tinted rounded squares.
- Pill corners on everything.
- A fake dashboard in the hero.
- A stat banner of made-up numbers.
- Fake reviews, logo walls, "Trusted by 10,000+", unsourced star ratings.
- Emoji feature cards.
- Three or more buttons in the hero.
- Rainbow or glowing charts.

**Layout**
- Everything centered.
- Fade-up on every section.
- Hover effects on every card.
- A visual on every section.

**Copy**
- Hype words: supercharge, seamless, unlock, magic, revolutionize, game-changing,
  next-gen, "AI-powered" on everything.
- Exclamation marks.
- Greeting headlines.
- Invented features, claims, data or reviews.
- Placeholder data like `[X]` or `$123,456`.

**Motion**
- Bounce, spring or overshoot.
- Pulse, ping or shimmer on things that aren't live.
- Floating loops, parallax, `hover:scale` on cards, `transition-all`.
- Animating width, height, top, left or margins.

**Template test:** if the product name could be swapped for another product's and the
screen would still fit, it isn't done.

---

## Always

- **Spacing:** every margin, padding, gap and fixed height is a multiple of 4.
  Equal things get equal sizes.
- **Color:**
  - One neutral ramp tinted toward the product's world.
  - Three text roles.
  - One accent, used rarely, with 4.5:1 contrast.
  - One light source.
- **Gradients:** in the interface, only a small tone shift inside one color. A
  background texture may break this once per page, under the skill's backgrounds rules.
- **Icons:** one line icon set, one size, one stroke, colored like its text.
- **Copy:**
  - The headline says what the product does, in plain words.
  - Buttons say exactly what happens.
  - Changes say what they're compared to.
  - Sentence case.
  - No periods on headlines, labels or buttons.
- **Buttons:** one main button per view; a second action is a text link.
- **Alignment:** long headlines align left.
- **Texture:** at most one background texture family per site, taken from the
  product's world.
- **Library components** (React Bits, Watermelon UI, Kokonut UI, ECharts, Anime.js):
  - Restyle them to this project's fonts, colors, radius, spacing and easing.
  - One showpiece per page.
  - Install from official sources only.
- **Motion:**
  - One easing curve: `cubic-bezier(0.22, 1, 0.36, 1)`.
  - Animate only transform, opacity and colors.
  - Respect `prefers-reduced-motion`.
- **Quality:**
  - Responsive down to mobile.
  - Visible keyboard focus.
  - Real hover and focus states.
  - Check the page in a screenshot if you can.

---

## Final checklist

- [ ] Direction written fresh from the brief; variety check done
- [ ] Only the two project fonts, self-hosted; none from the banned list
- [ ] Headings at 600 with −0.02em; running text 17px / 1.5 / ≤75ch; dense UI no smaller than 14px
- [ ] No eyebrows, ALL CAPS labels, 01/02/03, middle dots, link arrows, mono labels or serif-italic words
- [ ] Numbers use `tabular-nums` and one format
- [ ] Every spacing value is on the 4px scale
- [ ] One tinted neutral ramp, three text roles, one accent with enough contrast
- [ ] Nothing from "Never ship these"
- [ ] Headline says what it does; one main button
- [ ] Hero has a real visual with one bright moment; long pages have a second moment below the fold
- [ ] At most one texture family, used where the moment is, with readable text
- [ ] Library code restyled; one showpiece; official sources
- [ ] Motion uses one easing curve and respects reduced motion
- [ ] Template test passed
