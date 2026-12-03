---
name: anti-slop-design
description: Use when designing, building or redesigning a website, landing page, dashboard or app UI so it doesn't look AI-made: direction, layout, backgrounds, libraries, motion.
---

# Anti-slop design guide

How to design UI that looks chosen on purpose, not like the default AI page.

The project's **CLAUDE.md holds the hard rules** (fonts, banned looks, the 4px grid,
the checklist), and they win over anything here. If a project has no such rules, use
the defaults in this guide and propose five font pairings before building.

The one idea behind all of it: **keep the chrome quiet, and put all the richness into
one or two moments that only this product could have.**

---

## 1. Workflow

### A new screen
1. **Write the direction:** five short lines (section 2).
2. **Write a token plan:**
   - **Color:** 4 to 6 named hex values.
   - **Type:** the project's families and their roles.
   - **Layout:** a short description plus an ASCII wireframe, including alignment.
   - **Principles:** what makes this page unique.
3. **Review the plan.** If any part reads like what you'd make for any similar page,
   change it, and say what you changed and why.
4. **Variety check.** Write down the palette, hero layout and button style you'd
   reach for on any website. Then choose differently on at least two of the three,
   unless the brief clearly calls for the default. The habits to watch for are:
   - a pale grey-green or grey-blue background;
   - text on the left with a picture on the right;
   - one filled button next to one outlined button.
5. **Show the direction and plan,** and wait for an answer before building, unless
   told to just build it.
6. **Build in layers:** structure, then type, spacing, color, icons, copy, the hero and
   its moments, details, and motion last.
7. **Check:** screenshot the page if possible. Go through the project's checklist, run
   the template test, and remove one decoration before finishing.

### Redesigning an existing screen
1. Screenshot it first if you can, so you judge what people actually see.
2. Audit it against the project's "never ship these" list, naming each problem and
   where it is.
3. Decide how much to change:
   - **Heavy slop:** go through this whole guide.
   - **Light slop:** fix only what the audit found. Keep the existing brand, palette,
     type and layout, and put bigger ideas in the report as suggestions.
   - **No slop:** say so, suggest at most two or three small refinements with exact
     values, and apply them only if the user agrees.
4. Keep the product's features, content and section order. Never rename the product.

---

## 2. Finding the direction

Write five short lines. Base them on what the product does and who it's for, not on
what's trending.

- **Product:** what it does and for whom, in one plain sentence.
- **Character:** two or three concrete words that only fit this product's audience and
  subject. Avoid: clean, modern, sleek, minimal, premium, calm, exact, steady, warm.
- **World:** the place or material the product belongs to. It sets the ground color,
  the accent, the type treatment, the visual and any texture.
- **Moments:** one or two places that get rich color, material and detail.
- **Signature:** one small detail only this product would have, used consistently.

Don't copy wording from this guide into the direction. Every line must come from the
brief. If the brief doesn't say what the product is, propose a subject, audience and
main job, and confirm it before designing.

---

## 3. Type sizes

These sizes sit inside the project's font rules.

| Use | Size | Line height |
| --- | --- | --- |
| Small meta, captions | 13 to 14px | 20px |
| Body (running text) | 17px | 1.5 |
| Dense UI (tables, nav, labels) | 14 to 15px | 20 to 22px |
| Hero subhead | 18 to 20px, secondary color, max ~36rem wide | 1.5 |
| Page title | 28 to 36px | 1.15 |
| Hero headline | 56 to 72px desktop, 36 to 44px mobile | 1.02 to 1.08 |

- Treat the headline type as part of the design, not just a way to deliver words.
- Use a few sizes from one scale. Hierarchy comes from size and color.

---

## 4. Spacing values

Use the 4px scale: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128.

| Where | Value |
| --- | --- |
| Inside a control | 4 to 12 |
| Between related items | 2 to 8 |
| Between groups | 12 to 24 |
| Between sections | 32 to 64, or 80 to 128 on landing pages |
| Row heights | 32 compact, 36 default, 40 to 44 for touch |
| Padding | compact panels ~16, cards 20 to 24, page edges 24 to 32 |

- No one-off values like `mt-[13px]`.
- Space inside a group is smaller than the space between groups.
- Things line up: icons in one column, labels on one line, numbers right-aligned.
- One row height and one gap per list; one padding per row of cards.

---

## 5. Color

- **Neutral ramp:** build it tinted slightly toward the world, warm for paper, food and
  craft, ink-blue for night, water and technical tools. Keep saturation low.
- **Apps and dashboards:** keep surfaces close to grey and let the content carry the
  color. Landing pages can tint surfaces more.
- **Ground:** take it from the world: a real white, a deep tone, or a real color. Stay
  away from the cream + terracotta defaults (near `#F4F1EA` and `#D97757`) unless the
  brief asks for them.
- **Accent:** use it for the primary action, the selection, or the one number that
  matters. Take it from the brand or the world.
- **Semantic colors** carry meaning only, toned to fit the palette.
- **Borders:** quiet hairlines, the primary text color at 6 to 10% opacity.
- **Depth:**
  - **Dark themes:** surface steps and hairlines.
  - **Light themes:** small, soft, neutral shadows (`0 1px 2px rgba(0,0,0,.05)`).
- **One light source:** every shadow and highlight comes from the same direction.
- **One bright moment:** spend the boldness in one place and keep everything around it
  quiet.

---

## 6. Layout and hero

- **Huge, clear header.** The headline is big and plainly worded.
- **Open with the most characteristic thing in the product's world:** a headline, an
  image, a live demo or an interactive moment.
- **Hero options:** pick the one that suits the content. None is the default.
  - **A scene:** one image fills the hero edge to edge, its subject on one side, the
    headline on the calm empty part, the product view rising from the bottom edge.
  - **Headline over a large product view** that runs past the bottom of the screen.
  - **Type as the picture:** a very large headline as the main visual, with one small,
    precise object beside or inside it.
  - **Full-bleed color field:** a solid ground in the brand color, holding the headline
    and one object from the product's world.
  - **Asymmetric split:** text on one side, the visual taking at least half the width.
    Use it only when the visual really needs to sit beside the text.
  - Fully stacked and centered only works for a short hero with no visual.
- **Navigation stays quiet:**
  - Logo, the links and one button.
  - "Log in" is a text link.
  - On mobile, the links collapse into one menu button.
- **Compose the first screen as a whole:** no dead empty band. Either the hero fills
  the viewport or the product view runs past the bottom edge.
- **Something to stand on:** objects and previews sit on a real surface.
- **Depth: far, mid, close.** Build the hero in three layers.
- **Apps keep real proportions:**
  - Sidebar 240 to 280px.
  - Content capped around 1440 to 1600px.
  - Header 56 to 64px.
  - Never a narrow centered column.
- **Vary card sizes.** Equal cards side by side read as a template.
- **Keep it alive below the fold:** long pages get one more rich moment further down.
  That can be a detailed product view, a real object, or a section on a full-bleed
  color field.
- **On mobile:** stack in reading order with the visual after the actions, and
  simplify dense previews instead of shrinking them.

---

## 7. Details

- **Radius by size:**
  - Tags and keycaps 4 to 6.
  - Buttons and inputs 8 to 10.
  - Cards 12 to 16.
  - Panels 14 to 20.
  - Nested radius = outer − padding, never below 4.
- **Cards say something:** every card holds real, specific content.
- **Stat cards:** a label, a big tabular figure, and a change with its comparison. No
  filler sparklines or icons.
- **One product detail:** feature one specific, real detail rather than a grid of
  generic features.
- **Charts:**
  - One main chart, clearly the biggest thing on the screen.
  - Muted grid and sentence-case labels.
  - The accent on the series that matters, neutral steps for the rest.
  - A trend is a line, a comparison is bars, a share is one stacked bar or a ranked
    list.
- **Active state:** a small surface step with a hairline.
- **Keyboard shortcuts** appear as small keycaps.
- **Logo:** the product name in the heading font, plus a simple flat mark if there is
  one.
- **Icons:**
  - The project's own set, otherwise lucide, at 16 or 18px with a 1.5 stroke.
  - Same box width in every row.
  - An 8px gap to the label (12px for icons 18px and up).
  - Drop icons that add nothing.
- **Copy:**
  - Short labels (`Search`, not `Search anything...`).
  - Changes say what they compare to: `+12% vs last month`.
  - An action keeps its name through the flow ("Publish" leads to "Published").
  - Write from the user's side.
  - Errors say what went wrong and how to fix it.
  - Empty screens invite the next action.
  - Title pages by context (`October 2026`), not with a greeting.

---

## 8. Visuals

- **Decorative filler goes.** A landing hero gets a visual that shows something true.
- **First choice:** a scene from the product's world, with calm space for the text.
- **Second choice:** the real product built in code with plausible data, carrying one
  rich moment (a rendered object, a beautiful chart, a real photo).
- **Dashboards** rarely need generated images; their moments come from the product.
- **No text, fake buttons or logos baked into images.** Match image backgrounds to the
  page.
- **If you can't make an image,** build what you can in code, write the prompt for the
  rest, and leave a correctly sized slot. Never ship a labeled placeholder.

---

## 9. Backgrounds and texture

Flat, empty backgrounds are one reason AI pages feel lifeless. A texture or pictorial
background fixes that, if it belongs to the product.

| Family | Backgrounds | Good fit for |
| --- | --- | --- |
| **Material** | Felt texture, Paper texture, Grass texture, Speckled graphite, Fluted glass | Crafts, stationery, games, outdoor, sport, architecture, physical goods |
| **Print** | Halftone, Stippled gradients, Dithered images, Pixel mosaics, Square-dot grids, ASCII and pixels | Publishing, music, retro, developer tools, games, anything printed |
| **Lines** | Blueprint grids, Contour lines, Water ripples | Engineering, maps, hiking, travel, data, water and weather |
| **Light and color** | Thermal gradients, Grainy gradients, Iridescent shapes, Lens distortion, Blurred photos | Heat, energy, health sensors, photography, cosmetics, events, night |
| **Scenes and art** | Single-hue landscapes, Cloud sky, Impressionist paintings | Travel, wellness, weather, culture, calm consumer products |

- **One family per site, chosen from the world:**
  - A hiking app gets contour lines.
  - A print shop gets halftone.
  - A sleep app might get a cloud sky.
  - If none fits, use no texture.
- **Use it where the moment is:** the hero, or the one rich section below the fold.
  Never under every section.
- **Quiet by default:** keep it inside one color family at low contrast, so it reads
  as material. Turn it up only for the single bright moment.
- **Text stays readable:** 4.5:1 contrast over the busiest part. Add a solid plate or
  a calm area behind text if needed.
- **Thermal gradients and iridescent shapes** are hue to hue by nature. Use them only
  when the product is about heat, light, energy or a holographic material, and then
  only once. No purple, no neon.
- **Build it light:**
  - CSS gradients, SVG patterns, SVG `feTurbulence` noise, or a small canvas.
  - Or one optimized, self-hosted image (WebP/AVIF, ideally under 200 KB).
  - No video backgrounds unless asked.
- **Animated backgrounds:** slow, one at a time, paused off-screen, stopped under
  `prefers-reduced-motion`.
- **Paintings and photos:** only public-domain works (credited), the client's own
  images, or generated ones.

---

## 10. Component and effect libraries

These are good sources for the one moment: a gallery, a reveal, a chart, a hero effect.
They are not the design.

| Library | Use it for | Notes |
| --- | --- | --- |
| **React Bits**, reactbits.dev | 3D photo galleries, tilting cards, pixel and text effects, animated backgrounds; Texture Lab (noise, dithering, ASCII) and Background Studio | React. MIT + Commons Clause: fine in projects, don't resell the components. Install only from reactbits.dev; there are many unofficial npm copies. |
| **Watermelon UI**, ui.watermelon.sh | Landing-page blocks, dashboards and templates | React + Tailwind + shadcn/ui. MIT. |
| **Kokonut UI**, kokonutui.com | Cards and buttons to copy and paste | React + Tailwind + shadcn/ui + Motion. MIT. `npx shadcn@latest add @kokonutui/<name>` |
| **Apache ECharts**, echarts.apache.org | Almost any chart, including 3D globes and large datasets | Framework-free. Apache 2.0. |
| **Anime.js**, animejs.com | Animating SVG, DOM, timelines and staggers | Framework-free. MIT. |

- **Restyle everything:** use the project fonts, palette, radius scale, 4px spacing and
  easing. Demos ship with Inter, purple gradients, glows, pill badges and emoji; strip
  all of it.
- **One showpiece per page:** one gallery, one tilt or one pixel effect, not a sampler.
- **Check every component** against the project's "never ship these" list before
  keeping it.
- **Stack fit:** React Bits, Watermelon and Kokonut need React (usually also Tailwind +
  shadcn). For a plain HTML page, rebuild the idea instead of adding React. ECharts and
  Anime.js work anywhere.
- **Install from official sources only.** Pin versions, and read pasted code before
  keeping it.
- **ECharts:**
  - Register a custom theme from the palette: neutral steps for most series, the accent
    for the one that matters.
  - Sentence-case labels, the project fonts, `tabular-nums`.
  - Turn off the default rainbow colors, toolbox, shadows and bouncy entry animation.
  - Prefer the SVG renderer for small charts.
- **Anime.js:** use `cubicBezier(0.22, 1, 0.36, 1)` and the durations in section 11.
  Build one orchestrated timeline, not scattered tweens.
- **Pointer effects** (tilt cards, magnetic buttons, pixel reveals):
  - At most one per page.
  - Desktop pointer only; nothing on touch.
  - Tilt of about 6° at most.
  - Off under reduced motion.
- **Bundle cost:** don't pull in three.js for a small effect. Anything over about
  100 KB must be the page's main moment.

---

## 11. Motion values

- **Make it move, with purpose:** one orchestrated moment, like a page-load sequence or
  one reveal.
- **Entrance on load:** at most one. A short fade with a 6 to 12px rise, staggered 40
  to 60ms across six items or fewer.
- **Feedback:**
  - Hover is a quick color or surface change.
  - Press scales to 0.97–0.98.
  - Menus fade and rise a few pixels.
  - Changed numbers tween.
- **Easing:** `cubic-bezier(0.22, 1, 0.36, 1)`.
- **Durations:** 120 to 180ms for feedback, 160 to 220ms for menus, 300 to 500ms for
  entrances.

---

## Sources and credits

- **unslop** by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)),
  https://github.com/heydamir/unslop. CC BY 4.0, adapted.
- **frontend-design** skill by Anthropic,
  https://github.com/anthropics/skills/tree/main/skills/frontend-design. Apache 2.0,
  adapted.
- **@murphmaxxing reels:**
  - "9 (niche) UI tricks to fix your Claude Slop website":
    https://www.instagram.com/reels/DgTBC_AhYcE/
  - "20 niche UI tricks to fix an AI slop website":
    https://www.instagram.com/reel/Df-a8cRBQ_x/
- **@bendoescareer reel:** "5 Websites Every Vibe Coder Should Know":
  https://www.instagram.com/reels/DgKmsp3xCkv/
- **@charles.unemployed reel:** "22 Backgrounds to Make Designs Less Flat":
  https://www.instagram.com/reels/DffEWqKhKWo/
- **Where sources disagree,** the project's CLAUDE.md wins. For example, unslop
  suggests mono for figures and fonts like Inter or Instrument Serif; those are
  overridden.
