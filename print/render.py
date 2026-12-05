"""Render the A3 flyer (plain and print-shop versions), its preview and the 16:9 slide.

Usage, from anywhere:  python print/render.py
Needs: pip install playwright && python -m playwright install chromium
Writes into print/out/, which git ignores.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch()
    for bleed in (False, True):
        # 1123 x 1587 CSS pixels is A3 at 96 dpi. The bleed version adds 3 mm on every side.
        page = browser.new_page(viewport={"width": 1123 + (23 if bleed else 0), "height": 1587 + (23 if bleed else 0)},
                                device_scale_factor=2)
        page.goto((HERE / "flyer.html").as_uri(), wait_until="networkidle")
        if bleed:
            page.evaluate("document.body.classList.add('bleed')")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(1500)  # the web font has to be in before printing
        name = "ai-safety-aarhus-flyer-A3" + ("-print-shop-3mm-bleed" if bleed else "")
        width, height = ("303mm", "426mm") if bleed else ("297mm", "420mm")
        page.pdf(path=str(OUT / f"{name}.pdf"), width=width, height=height, print_background=True,
                 margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        if not bleed:
            page.screenshot(path=str(OUT / "ai-safety-aarhus-flyer-A3-preview.png"))
    page = browser.new_page(viewport={"width": 1920, "height": 1080})
    page.goto((HERE / "slide.html").as_uri(), wait_until="networkidle")
    page.wait_for_timeout(1500)
    page.screenshot(path=str(OUT / "ai-safety-aarhus-slide.png"))
    browser.close()
print("rendered into", OUT)
