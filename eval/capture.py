"""Screenshot every built page and run the rule checks.

Usage: python3 eval/capture.py eval/runs/<run>

Writes, for each page folder: desktop.png (1440x900 first screen), full.png (whole
page), mobile.png (390x844 first screen). Writes <run>/checks.json with the rule
results for every page.
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).parent))
from checks import check_page  # noqa: E402


def main():
    run = Path(sys.argv[1]).resolve()
    pages = sorted(run.glob("pages/*/*/run*/index.html"))
    if not pages:
        sys.exit("No pages found. Run generate.py first.")
    results = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for html in pages:
            folder = html.parent
            uri = html.as_uri()
            d = browser.new_page(viewport={"width": 1440, "height": 900})
            d.goto(uri)
            d.wait_for_timeout(2000)
            d.screenshot(path=str(folder / "desktop.png"))
            d.screenshot(path=str(folder / "full.png"), full_page=True)
            results[str(folder.relative_to(run))] = check_page(html, d)
            d.close()
            m = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
            m.goto(uri)
            m.wait_for_timeout(1500)
            m.screenshot(path=str(folder / "mobile.png"))
            m.close()
            print("captured", folder.relative_to(run))
        browser.close()
    (run / "checks.json").write_text(json.dumps(results, indent=1))
    print(f"Next: python3 eval/make_packet.py {sys.argv[1]}")


if __name__ == "__main__":
    main()
