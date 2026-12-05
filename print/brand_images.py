"""Favicon, iPhone icon and the WhatsApp group photo, drawn from the logo. Usage: python print/brand_images.py (writes into print/out/)."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
repo = HERE.parent; out = HERE / "out"; out.mkdir(exist_ok=True)
light = (repo/'assets/symbol-light.svg').read_text(encoding='utf-8')
font = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@800&display=block">'
def page(body, size, bg):
    return f'''<html><head>{font}<style>html,body{{margin:0;width:{size}px;height:{size}px;background:{bg};overflow:hidden}}
    body{{display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:"Plus Jakarta Sans",sans-serif}}
    svg{{display:block}}</style></head><body>{body}</body></html>'''
dol = lambda w: light.replace('<svg ', f'<svg width="{w}" ', 1)
jobs = [
  # favicon: dolphin only, transparent, fills the square width
  ('favicon.png', 512, 'transparent', dol(496), True),
  # iPhone home screen icon: iOS paints transparency black, so white behind it
  ('apple-touch-icon.png', 180, '#FFFFFF', dol(150), False),
  # WhatsApp group photo: white, dolphin and name inside the circle WhatsApp crops to
  ('whatsapp-group.png', 640, '#FFFFFF',
   dol(380) + '<div style="margin-top:26px;text-align:center;font-weight:800;font-size:76px;line-height:1.02;letter-spacing:-2px;color:#0B1720">AI Safety<br><span style="color:#1D5C96">Aarhus</span></div>', False),
]
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, size, bg, body, transparent in jobs:
        pg = b.new_page(viewport={'width': size, 'height': size})
        pg.set_content(page(body, size, bg)); pg.wait_for_timeout(1500)
        pg.evaluate('document.fonts.ready')
        pg.screenshot(path=str(out/name), omit_background=transparent)
        print('ok', name)
    b.close()
