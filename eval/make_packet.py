"""Build the blinded judge packet for an outside AI (Gemini, ChatGPT, ...).

Usage: python3 eval/make_packet.py eval/runs/<run> [--seed 7]

Writes <run>/judge/:
  judge_packet.pdf  - one page per comparison (left vs right) plus two "set" pages
  JUDGE_PROMPT.md   - the prompt to paste in with the PDF
Writes <run>/key.json - which side is A or B. Do NOT upload this to the judge.

Every A/B pair is shown twice, once each way round, under different IDs, in a shuffled
order. That lets score.py measure position bias.
"""
import argparse
import json
import random
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

EVAL = Path(__file__).resolve().parent
W, H = 2400, 1500
EXTRA_H = 230  # room for per-change questions under each comparison
BG, INK, MUTED, LINE = (250, 250, 248), (22, 23, 21), (95, 98, 92), (220, 220, 215)


def font(size, bold=False):
    path = EVAL / "fonts" / ("funnel-display.woff2" if bold else "host-grotesk.woff2")
    for p in (path, "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try:
            f = ImageFont.truetype(str(p), size)
            if bold:
                try:
                    f.set_variation_by_axes([600])
                except Exception:
                    pass
            return f
        except Exception:
            continue
    return ImageFont.load_default()


def wrap(draw, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur] if cur else lines


def fit(img, box_w, box_h):
    im = img.copy()
    im.thumbnail((box_w, box_h), Image.LANCZOS)
    return im


def column(canvas, draw, x, label, folder):
    draw.text((x, 230), label, font=font(44, True), fill=INK)
    desk = Image.open(folder / "desktop.png").convert("RGB")
    mob = Image.open(folder / "mobile.png").convert("RGB")
    # desktop on the left of the column, phone to its right
    colw = 1120
    d = fit(desk, colw - 290, 700)
    m = fit(mob, 260, 1150)
    canvas.paste(d, (x, 300))
    draw.rectangle([x, 300, x + d.width, 300 + d.height], outline=LINE, width=2)
    canvas.paste(m, (x + colw - m.width, 300))
    draw.rectangle([x + colw - m.width, 300, x + colw, 300 + m.height], outline=LINE, width=2)
    # the next two desktop screens further down the page, under the first screen
    full = Image.open(folder / "full.png").convert("RGB")
    y0 = 300 + d.height + 70
    draw.text((x, y0 - 44), "Further down", font=font(28), fill=MUTED)
    seg_w = (colw - 290 - 20) // 2
    for i, top in enumerate((900, 1800)):
        if full.height <= top + 100:
            break
        seg = full.crop((0, top, 1440, min(top + 900, full.height)))
        seg = fit(seg, seg_w, 420)
        sx = x + i * (seg_w + 20)
        canvas.paste(seg, (sx, y0))
        draw.rectangle([sx, y0, sx + seg.width, y0 + seg.height], outline=LINE, width=2)


def comparison_page(cid, brief, left, right, extra=()):
    c = Image.new("RGB", (W, H + (EXTRA_H if extra else 0)), BG)
    dr = ImageDraw.Draw(c)
    dr.text((60, 40), f"{cid}  —  {brief['kind']}", font=font(52, True), fill=INK)
    y = 112
    for line in wrap(dr, "Brief: " + brief["brief"], font(28), W - 120)[:3]:
        dr.text((60, y), line, font=font(28), fill=MUTED)
        y += 36
    column(c, dr, 60, "Left", left)
    column(c, dr, 1220, "Right", right)
    dr.line([(1190, 230), (1190, H - 60)], fill=LINE, width=3)
    if extra:
        y = H - 20
        dr.line([(60, y), (W - 60, y)], fill=LINE, width=2)
        dr.text((60, y + 16), "Extra questions for this page (answer in \"extra\")",
                font=font(30, True), fill=INK)
        y += 60
        for q in extra:
            for line in wrap(dr, f"{q['key']}: {q['text']}", font(26), W - 120)[:2]:
                dr.text((60, y), line, font=font(26), fill=MUTED)
                y += 32
    return c


def set_page(name, folders):
    c = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(c)
    dr.text((60, 40), f"Set {name}: desktop first screens, one per brief",
            font=font(52, True), fill=INK)
    n = len(folders)
    cols = 4 if n > 6 else 3
    gap, top = 30, 150
    cw = (W - 120 - gap * (cols - 1)) // cols
    ch = int(cw * 900 / 1440)
    for i, f in enumerate(folders):
        r, k = divmod(i, cols)
        im = fit(Image.open(f / "desktop.png").convert("RGB"), cw, ch)
        x, y = 60 + k * (cw + gap), top + r * (ch + gap + 10)
        if y + ch > H:
            break
        c.paste(im, (x, y))
        dr.rectangle([x, y, x + im.width, y + im.height], outline=LINE, width=2)
    return c


EXTRA_PROMPT = """
## Extra questions

Some comparison pages list **extra questions** at the bottom, each with a key such as
`q_wrap`. Answer each one listed on that page with `left`, `right` or `tie`, in an
`"extra"` object inside that comparison. Use `tie` when the page doesn't show enough to
tell, or both are equally good. For example:

```json
"extra": {"q_wrap": "left", "q_filler": "tie"}
```

Answer only the questions listed on that page.
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--seed", type=int, default=None)
    args = ap.parse_args()
    run = Path(args.run).resolve()
    meta = json.loads((run / "meta.json").read_text())
    rng = random.Random(args.seed)
    changes = json.loads((run / "changes.json").read_text()) if (run / "changes.json").exists() else {}
    def extra_for(bid):
        return [q for q in changes.get("questions", [])
                if q["briefs"] == "all" or bid in q["briefs"]]
    briefs = {b["id"]: b for b in meta["briefs"]}

    pairs = []
    for b in meta["briefs"]:
        for n in range(1, meta["runs"] + 1):
            a = run / "pages" / "A" / b["id"] / f"run{n}"
            bb = run / "pages" / "B" / b["id"] / f"run{n}"
            if (a / "desktop.png").exists() and (bb / "desktop.png").exists():
                pairs.append((b["id"], n, a, bb))
    if not pairs:
        raise SystemExit("No captured pairs. Run capture.py first.")

    shows = []
    for brief_id, n, a, b in pairs:
        shows.append({"brief": brief_id, "run": n, "left": "A", "right": "B", "L": a, "R": b})
        shows.append({"brief": brief_id, "run": n, "left": "B", "right": "A", "L": b, "R": a})
    rng.shuffle(shows)

    out = run / "judge"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    sets = ["A", "B"]
    rng.shuffle(sets)
    set_names = {"X": sets[0], "Y": sets[1]}

    pages, key = [], {"comparisons": {}, "sets": set_names}
    for i, s in enumerate(shows, 1):
        cid = f"C{i:02d}"
        key["comparisons"][cid] = {"brief": s["brief"], "run": s["run"],
                                   "left": s["left"], "right": s["right"]}
        pages.append(comparison_page(cid, briefs[s["brief"]], s["L"], s["R"], extra_for(s["brief"])))
    for name in ("X", "Y"):
        v = set_names[name]
        folders = [run / "pages" / v / b["id"] / "run1" for b in meta["briefs"]
                   if (run / "pages" / v / b["id"] / "run1" / "desktop.png").exists()]
        pages.append(set_page(name, folders))

    pages[0].save(out / "judge_packet.pdf", save_all=True, append_images=pages[1:],
                  resolution=150, quality=80)
    prompt = (EVAL / "prompts" / "JUDGE_PROMPT.md").read_text()
    if changes.get("questions"):
        prompt += EXTRA_PROMPT
    prompt += f"\n\nThe PDF has {len(shows)} comparison pages (C01 to C{len(shows):02d}) and two set pages (X and Y).\n"
    (out / "JUDGE_PROMPT.md").write_text(prompt)
    (run / "key.json").write_text(json.dumps(key, indent=1))
    size = (out / "judge_packet.pdf").stat().st_size / 1e6
    print(f"Wrote {out}/judge_packet.pdf "
          f"({len(pages)} pages, {size:.1f} MB) and JUDGE_PROMPT.md")
    print("Upload both to the judge. Keep key.json to yourself.")
    print(f"Then save the judge's JSON answer as {run.name}/judge_answers.json and run:")
    print(f"  python3 eval/score.py {args.run}")


if __name__ == "__main__":
    main()
