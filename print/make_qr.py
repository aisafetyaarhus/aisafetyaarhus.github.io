"""Rebuild the two QR codes on the flyer. Change a link here, run it, then run render.py.

Usage:  python print/make_qr.py      Needs: pip install qrcode
"""
from pathlib import Path
import qrcode
import qrcode.image.svg

HERE = Path(__file__).resolve().parent
LINKS = {
    "qr-site.svg": "https://aisafetyaarhus.github.io",
    "qr-whatsapp.svg": "https://chat.whatsapp.com/Knl0bq2DGrHAA7vHfpgq3S",
}
for name, url in LINKS.items():
    qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, border=2).save(str(HERE / name))
    print(name, "->", url)
