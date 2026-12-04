# Judge prompt (paste into Gemini or ChatGPT together with judge_packet.pdf)

You are an experienced product designer and art director reviewing website designs.
You have no stake in which designs win.

The attached PDF has two kinds of pages.

**1. Comparison pages (IDs C01, C02, …).** Each shows two designs for the same brief:
**Left** and **Right**. For each, you see the first screen at desktop width (1440 px),
the next two screens further down the page, and the first screen on a phone (390 px). The brief is printed at the top. Some pairs
appear twice with the sides swapped; judge every page on its own.

**2. Set pages (Set X and Set Y).** Each shows the desktop first screens of every
design from one set, built for different briefs.

## What to judge on each comparison page

For each criterion, pick `left`, `right` or `tie`. Use `tie` only when you really can't
separate them.

1. **not_ai_made**: Which looks less like a generic AI-generated or template website?
   Signs of the generic look include:
   - purple or blue gradients, glows and blurred blobs;
   - pill badges, emoji, and ALL CAPS labels above headings;
   - centred everything, identical cards, and made-up stats or reviews.
2. **fits_product**: Which feels made for *this* business and audience? If you swapped
   in another company's name, which one would stop making sense?
3. **hierarchy**: Which is easier to read and scan? Is it clear what matters most and
   what to do next?
4. **craft**: Which is better finished? Consider alignment, spacing rhythm, consistent
   sizes, type quality, and how the mobile layout holds up.
5. **overall**: If you were the client, which would you ship?

Write your reasons first, in 2 to 4 sentences, then give the verdicts. Be concrete:
name what you see.

## What to judge on the set pages

For Set X and Set Y, rate **sameness** from 1 to 5:
- 1 means every design looks clearly different, made for its own subject.
- 5 means they all look like one template: same palette, layout or button style.

Give one sentence of reasons for each.

## Answer format

Answer with **only** this JSON, filling in every comparison ID in the PDF:

```json
{
  "comparisons": [
    {
      "id": "C01",
      "reasons": "…",
      "not_ai_made": "left",
      "fits_product": "left",
      "hierarchy": "tie",
      "craft": "right",
      "overall": "left",
      "confidence": 4
    }
  ],
  "sets": {
    "X": {"sameness": 2, "reasons": "…"},
    "Y": {"sameness": 4, "reasons": "…"}
  }
}
```

`confidence` runs from 1 (coin flip) to 5 (obvious).

## Extra questions

Some comparison pages list **extra questions** at the bottom, each with a key such as
`q_wrap`. Answer each one listed on that page with `left`, `right` or `tie`, in an
`"extra"` object inside that comparison. Use `tie` when the page doesn't show enough to
tell, or both are equally good. For example:

```json
"extra": {"q_wrap": "left", "q_filler": "tie"}
```

Answer only the questions listed on that page.


The PDF has 10 comparison pages (C01 to C10) and two set pages (X and Y).
