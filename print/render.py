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
    # The two-slide deck: one image per slide at twice the size, so it stays sharp on a projector.
    page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=2)
    page.goto((HERE / "slides.html").as_uri(), wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(1500)
    shots = []
    for sid in ("s1", "s2"):
        path = OUT / f"ai-safety-aarhus-slides-{sid}.png"
        page.locator(f"#{sid}").screenshot(path=str(path))
        shots.append(path)
    browser.close()

NOTES = [
    "AI Safety Aarhus is a new group for anyone in Aarhus who wants to understand AI safety, from any field. "
    "Every other week we review AI news and papers, from general to technical. We run short team projects that test "
    "a published result, and we meet people who care where AI is going.",
    "The first meeting is in spring 2027. Scan the left code to sign up and get the date, or the right one to join "
    "the WhatsApp group. No machine learning background is needed.",
]

from pptx import Presentation
from pptx.util import Emu

deck = Presentation()
deck.slide_width, deck.slide_height = Emu(12192000), Emu(6858000)  # 16:9
for shot, note in zip(shots, NOTES):
    slide = deck.slides.add_slide(deck.slide_layouts[6])
    slide.shapes.add_picture(str(shot), 0, 0, width=deck.slide_width, height=deck.slide_height)
    slide.notes_slide.notes_text_frame.text = note
deck.save(str(OUT / "ai-safety-aarhus-slides.pptx"))

from PIL import Image
images = [Image.open(s).convert("RGB") for s in shots]
images[0].save(OUT / "ai-safety-aarhus-slides.pdf", save_all=True, append_images=images[1:], resolution=200)
print("rendered into", OUT)
