# Print and Brand Kit

Everything needed to remake the AI Safety Aarhus flyer, slide, icons and logo images, with the links they point to.

## Links

| What | Link |
| --- | --- |
| Website | https://aisafetyaarhus.github.io |
| Sign-up form | https://docs.google.com/forms/d/e/1FAIpQLSdGWiOwQ1su3Fn2p07xMiUgVgm_V2buCT7Jbk_GhCmSqkudmw/viewform |
| WhatsApp group | https://chat.whatsapp.com/Knl0bq2DGrHAA7vHfpgq3S |
| GitHub organisation | https://github.com/aisafetyaarhus |
| This repository | https://github.com/aisafetyaarhus/aisafetyaarhus.github.io |
| Contact | jady.pamella@ece.au.dk |

The finished PDFs and images are kept in the organisers' Google Drive folder "AI Safety / Divulgação", not in this repository.

## The Flyer

![A3 flyer](previews/flyer-A3-preview.png)

A3 portrait, built as a web page (`flyer.html` and `print.css`) and printed to PDF. Two versions come out:

- `ai-safety-aarhus-flyer-A3.pdf`: 297 × 420 mm, for an office printer.
- `ai-safety-aarhus-flyer-A3-print-shop-3mm-bleed.pdf`: 303 × 426 mm with 3 mm bleed on every side, for a print shop. The dark band runs into the bleed so no white edge shows after trimming.

Both QR codes are checked after every render: the large one opens the website, the small one the WhatsApp group.

### Change the First Meeting Date

1. In `flyer.html`, replace `Spring 2027` with the date, and the line under it if needed.
2. Run `python print/render.py`.
3. Check `print/out/ai-safety-aarhus-flyer-A3-preview.png`, then copy the two PDFs and the preview to the Drive folder.

### Change a Link in a QR Code

1. Edit the link in `make_qr.py`.
2. Run `python print/make_qr.py`, then `python print/render.py`.
3. Scan both codes on the preview with a phone before printing.

### Earlier Versions

The tag `flyer-v1-2026-12-05` holds the flyer with numbers 01 to 03 in place of the icons. To see it: `git show flyer-v1-2026-12-05:print/flyer.html`. Its PDFs are in the Drive folder under `backup-flyer-v1-2026-12-05`.

Tried and dropped in December 2026: a drawn Aarhus skyline at the bottom of the dark band, and the AI skyline below as a footer.

## Icons

| Talk About It | Build Something | Meet People |
| --- | --- | --- |
| ![Talk](icon-talk.svg) | ![Build](icon-build.svg) | ![People](icon-people.svg) |

Drawn by `lowpoly.py` in the style of the logo: Delaunay triangles from mint to blue with thin dark seams. The same script draws `skyline-aarhus.svg`, a skyline with ARoS, the City Hall, the Cathedral, Dokk1, the Iceberg and the Lighthouse. To change a shape, edit its points in `lowpoly.py` and run `python print/lowpoly.py`.

## Logo Images

![Leaping dolphin](previews/logo-leap.png)

`assets/logo-leap.svg` is the logo dolphin turned to leap over a sea of network nodes. It uses the real logo triangles, so it stays identical to the logo at any size. Remake it with `python print/leap.py`.

![WhatsApp group photo](previews/whatsapp-group.png)

`brand_images.py` draws the favicon, the iPhone home screen icon and the WhatsApp group photo (white, dolphin and name inside the circle WhatsApp crops to). Run `python print/brand_images.py` and pick the files up in `print/out/`. The same photo is the GitHub organisation avatar. GitHub has no API for avatars, so it is uploaded by hand under the organisation settings.

## AI Skyline

![AI skyline](previews/skyline-ai.jpg)

Generated with Canva AI in December 2026 and kept for posts and slides. It is an AI image: the buildings are inspired by Aarhus (ARoS, the Cathedral, the Iceberg) and are not exact. Use `skyline-aarhus.svg` when the buildings have to be right.

## The Slides

![Slide 1](previews/slides-s1.png)

![Slide 2](previews/slides-s2.png)

`slides.html` holds two 16:9 slides in the flyer's look, for presenting the group at other events: the question and the three reasons, then the first meeting with both QR codes. `render.py` renders them to `print/out/ai-safety-aarhus-slides.pptx` (one picture per slide, with speaker notes) and `.pdf`. To change a word, edit `slides.html` and render again.

`slide.html` is the older single slide from December 2026, kept for reference.

## Setting Up

```sh
pip install playwright qrcode scipy matplotlib numpy pillow
python -m playwright install chromium
```

Every script resolves its paths from its own folder, so it can run from anywhere. Outputs go to `print/out/`, which git ignores.

## Printing Notes

- Fonts are Plus Jakarta Sans from Google Fonts, embedded in the PDF. Chrome embeds them as Type 3 fonts. If a print shop asks for outlined or Type 1 fonts, send the bleed PDF through their preflight or export it again from a design tool.
- Brand colours: deep navy `#0B1720`, mint `#9FDDC2`, sky `#9CC9F0`, green `#2E8B6A`, blue `#1D5C96`. The tokens are at the top of `print.css`.
