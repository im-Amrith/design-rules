"""Rule checks for one built page: a static scan of the source plus measurements of
the rendered page. Used by capture.py. These are heuristics: they catch the
measurable rules in CLAUDE.md, not taste.
"""
import colorsys
import re
from pathlib import Path

BANNED_FONTS = ["inter", "geist", "roboto", "arial", "space grotesk", "sora",
                "instrument serif", "fraunces", "bricolage grotesque", "newsreader",
                "system-ui"]
HYPE = ["supercharge", "seamless", "unlock", "magic", "revolution", "game-chang",
        "next-gen", "ai-powered", "effortless", "cutting-edge", "world-class", "elevate"]
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿✨]")
FAKE_STAT_RE = re.compile(r"(\d{1,3}(?:,\d{3})+\+|\d+k\+|99(?:\.\d+)?%|24/7|\b10x\b)", re.I)

# (key, label, how to read the value) - the order used in reports
RULES = [
    ("banned_fonts", "Banned fonts named in CSS", "list"),
    ("google_fonts_link", "Links to Google Fonts", "bool"),
    ("mono_outside_code", "Monospace outside code", "count"),
    ("caps_elements", "Text rendered in ALL CAPS", "count"),
    ("middle_dots", "Middle dots in text", "count"),
    ("arrows", "Arrow characters in text", "count"),
    ("zero_numbering", "01/02/03 numbering", "count"),
    ("emoji", "Emoji in text", "count"),
    ("exclamations", "Exclamation marks", "count"),
    ("hype_words", "Hype words", "list"),
    ("fake_stats", "Stat-banner patterns", "list"),
    ("purple", "Purple colors", "count"),
    ("hue_gradients", "Hue-to-hue gradients", "count"),
    ("gradient_text", "Gradient text", "bool"),
    ("italic", "Italic styling", "count"),
    ("transition_all", "transition: all", "count"),
    ("off_grid", "Spacing values off the 4px grid", "list"),
    ("no_tabular", "Missing tabular-nums", "bool"),
    ("no_reduced_motion", "No reduced-motion handling", "bool"),
    ("heading_weight", "Heading weight not 600", "bool"),
    ("body_size", "Running text outside 17-20px", "bool"),
    ("orphan_headlines", "Headings ending in one stranded word", "count"),
    ("low_contrast", "Text below contrast minimum", "count"),
]

# measured for per-change reports, not counted as rule failures
INFO = ["mono_in_code", "no_direction", "no_text_wrap", "loading_signals", "css_tokens",
        "raw_hex_outside_tokens"]


def _rgb(h):
    h = h.lstrip("#")
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h[:3])
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _colors(css):
    out = [_rgb(m.group(0)) for m in re.finditer(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b", css)]
    out += [tuple(int(m.group(i)) / 255 for i in (1, 2, 3))
            for m in re.finditer(r"rgba?\(\s*(\d+)[ ,]+(\d+)[ ,]+(\d+)", css)]
    return out


def _purple(c):
    h, l, s = colorsys.rgb_to_hls(*c)
    return 0.68 <= h <= 0.86 and s > 0.35 and 0.15 < l < 0.85


def static_scan(src):
    low = src.lower()
    css = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", src, re.S | re.I))
    css += "\n" + "\n".join(re.findall(r'style="([^"]*)"', src))
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", src, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"&[a-z#0-9]+;", " ", text)

    fonts = " ".join(re.findall(r"font-family\s*:\s*([^;}]+)", css, re.I) +
                     [v for v in re.findall(r"--[\w-]+\s*:\s*([^;}]+)", css)
                      if re.search(r"serif|sans|mono|system-ui", v, re.I)]).lower()
    spacing = []
    for _, val in re.findall(r"(margin|padding|gap|row-gap|column-gap)[a-z-]*\s*:\s*([^;}\"]+)", css, re.I):
        spacing += [float(v) for v in re.findall(r"(-?\d+(?:\.\d+)?)px", val)]
    off = sorted({v for v in spacing if v and abs(v) % 4 and abs(v) not in (1, 2)})

    hue_grads = 0
    for g in re.findall(r"(?:linear|radial|conic)-gradient\(([^;]*?)\)\s*[;}\"]", css, re.I):
        hues = {round(colorsys.rgb_to_hls(*c)[0], 1) for c in _colors(g)
                if colorsys.rgb_to_hls(*c)[2] > 0.25}
        hue_grads += len(hues) >= 2

    return {
        "banned_fonts": sorted({f for f in BANNED_FONTS if re.search(r"\b" + re.escape(f) + r"\b", fonts)}),
        "google_fonts_link": "fonts.googleapis.com" in low or "fonts.gstatic.com" in low,
        "middle_dots": text.count("·") + text.count("•"),
        "arrows": len(re.findall("[→↗➜»]", text)),
        "zero_numbering": len(re.findall(r"(?<![\d.,:/])0[1-9](?![\d.,:/%])", text)),
        "emoji": len(EMOJI_RE.findall(text)),
        "exclamations": text.count("!"),
        "hype_words": sorted({w for w in HYPE if w in text.lower()}),
        "fake_stats": sorted({m.group(0) for m in FAKE_STAT_RE.finditer(text)}),
        "purple": sum(_purple(c) for c in _colors(css)),
        "hue_gradients": hue_grads,
        "gradient_text": bool(re.search(r"background-clip\s*:\s*text", css, re.I)),
        "italic": len(re.findall(r"font-style\s*:\s*italic", css, re.I)),
        "transition_all": len(re.findall(r"transition\s*:\s*all|transition-property\s*:\s*all", css, re.I)),
        "off_grid": off,
        "no_tabular": "tabular-nums" not in low,
        "no_reduced_motion": "prefers-reduced-motion" not in low,
        "no_text_wrap": not re.search(r"text-wrap(?:-style)?\s*:\s*balance", css, re.I),
        "no_direction": not any(re.search(r"world", c, re.I) and re.search(r"signature|moment", c, re.I)
                                for c in re.findall(r"<!--(.*?)-->|/\*(.*?)\*/", src, re.S) for c in [c[0] or c[1]]),
        "loading_signals": len({k for k in ("aria-busy", "aria-live", "skeleton", "is-loading",
                                            "loading", "saving", "spinner", "progress", ":disabled",
                                            "role=\"status\"", "toast")
                                if k in low}),
        "css_tokens": len(set(re.findall(r"(--[\w-]+)\s*:", css))),
        "raw_hex_outside_tokens": len(re.findall(r"(?<!--)(?<![\w-])(?:[a-z-]+)\s*:\s*[^;{}]*#[0-9a-fA-F]{3,6}\b",
                                                 re.sub(r"--[\w-]+\s*:[^;}]*", "", css))),
    }


RENDER_JS = r"""() => {
  const h = document.querySelector('h1') || document.querySelector('h2');
  let caps = 0; const sizes = {};
  for (const el of document.querySelectorAll('body *')) {
    const t = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
    if (!t) continue;
    const s = getComputedStyle(el);
    if (s.textTransform === 'uppercase') caps++;
    if (el.matches('p') && t.length > 80) sizes[s.fontSize] = (sizes[s.fontSize] || 0) + t.length;
  }
  const hs = h ? getComputedStyle(h) : null;
  // monospace outside code
  const isMono = f => /mono|courier|consolas|menlo/i.test(f.split(',')[0]);
  let monoOut = 0, monoCode = 0;
  for (const el of document.querySelectorAll('body *')) {
    const t = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
    if (!t) continue;
    if (!isMono(getComputedStyle(el).fontFamily)) continue;
    // terminal and editor mock-ups count as code even without code/pre markup
    const inMock = el.closest('code,pre,kbd,samp,[class*="term"],[class*="console"],[class*="editor"],[class*="shell"],[class*="cli"]');
    if (inMock) monoCode++; else monoOut++;
  }
  // headings whose last line is a single word
  let orphans = 0;
  for (const hd of document.querySelectorAll('h1,h2,h3')) {
    const r0 = hd.getBoundingClientRect();
    if (!r0.width || getComputedStyle(hd).visibility === 'hidden') continue;
    const walker = document.createTreeWalker(hd, NodeFilter.SHOW_TEXT);
    const tops = [];
    let n;
    while ((n = walker.nextNode())) {
      const re = /\S+/g; let m;
      while ((m = re.exec(n.textContent))) {
        const rg = document.createRange(); rg.setStart(n, m.index); rg.setEnd(n, m.index + m[0].length);
        const rr = rg.getBoundingClientRect(); if (rr.width) tops.push(Math.round(rr.top));
      }
    }
    if (tops.length > 2) {
      const last = Math.max(...tops), lines = new Set(tops).size;
      if (lines > 1 && tops.filter(t => Math.abs(t - last) < 4).length === 1) orphans++;
    }
  }
  // text contrast against the nearest solid background
  const parse = c => { const m = c.match(/[\d.]+/g); return m ? m.map(Number) : [0,0,0,0]; };
  const lum = ([r,g,b]) => { const f = v => { v/=255; return v <= .03928 ? v/12.92 : ((v+.055)/1.055)**2.4; }; return .2126*f(r)+.7152*f(g)+.0722*f(b); };
  let low = 0;
  for (const el of document.querySelectorAll('body *')) {
    const t = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
    if (t.length < 2) continue;
    const st = getComputedStyle(el), rr = el.getBoundingClientRect();
    if (!rr.width || st.visibility === 'hidden' || parseFloat(st.opacity) === 0) continue;
    let bg = null, p = el, unknown = false;
    // text drawn over a picture can't be judged from CSS colors alone
    const cx = rr.left + rr.width / 2, cy = rr.top + rr.height / 2;
    if (cy > 0 && cy < innerHeight) {
      const stack = document.elementsFromPoint(cx, cy);
      const i = stack.indexOf(el);
      if (stack.slice(i + 1).some(x => x.matches('img,svg,canvas,video,picture') || x.closest('svg'))) continue;
    }
    while (p) {
      const ps = getComputedStyle(p);
      if (ps.backgroundImage && ps.backgroundImage !== 'none') { unknown = true; break; }
      const c = parse(ps.backgroundColor);
      if (c.length < 4 || c[3] > .9) { bg = c; break; }
      p = p.parentElement;
    }
    if (unknown) continue;
    bg = bg || [255,255,255];
    const fg = parse(st.color);
    const a = fg.length > 3 ? fg[3] : 1;
    const mix = [0,1,2].map(i => fg[i]*a + bg[i]*(1-a));
    const L1 = lum(mix), L2 = lum(bg);
    const ratio = (Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
    const big = parseFloat(st.fontSize) >= 24;
    if (ratio < (big ? 3 : 4.5)) low++;
  }
  const top = Object.entries(sizes).sort((a, b) => b[1] - a[1])[0];
  return { caps, mono_outside_code: monoOut, mono_in_code: monoCode, orphans, low,
           heading_weight: hs ? hs.fontWeight : null,
           heading_font: hs ? hs.fontFamily : null,
           body_size: top ? top[0] : null,
           fonts_loaded: [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family) };
}"""


def check_page(html_path, page):
    """page: a Playwright page already showing html_path at desktop width."""
    src = Path(html_path).read_text(encoding="utf-8", errors="ignore")
    res = static_scan(src)
    r = page.evaluate(RENDER_JS)
    res["caps_elements"] = r["caps"]
    res["mono_outside_code"] = r["mono_outside_code"]
    res["mono_in_code"] = r["mono_in_code"]
    res["orphan_headlines"] = r["orphans"]
    res["low_contrast"] = r["low"]
    res["heading_weight"] = r["heading_weight"] not in (None, "600")
    bs = r["body_size"]
    # running text should be 17px; 18-20px hero subheads are allowed
    res["body_size"] = bs is not None and not (17 <= float(bs.rstrip("px")) <= 20)
    res["_rendered"] = r
    return res


def failed(res):
    """Names of rules this page broke."""
    out = []
    for key, _, kind in RULES:
        v = res.get(key)
        if (kind == "bool" and v) or (kind == "count" and v) or (kind == "list" and v):
            out.append(key)
    return out
