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
    ("monospace", "Monospace used", "bool"),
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
]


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
        "monospace": bool(re.search(r"monospace|\bmono\b|courier|consolas", fonts)),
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
    }


RENDER_JS = """() => {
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
  const top = Object.entries(sizes).sort((a, b) => b[1] - a[1])[0];
  return { caps, heading_weight: hs ? hs.fontWeight : null,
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
