# AI Safety Aarhus

One-page website of AI Safety Aarhus, a group in Aarhus for anyone who wants to learn about and discuss AI safety. It is published with GitHub Pages at https://aisafetyaarhus.github.io.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | The page: what the group does, the first meeting and the link to the sign-up form |
| `styles.css` | All styles, with the brand colours as tokens and a dark theme |
| `main.js` | Developer attribution in the browser console |
| `assets/lockup-light.png`, `assets/lockup-dark.png` | The logo with the name, for the header in the light and the dark theme |
| `assets/symbol-dark.svg` | The faceted dolphin for the dark hero, as in the decided site banner |
| `assets/symbol-light.svg` | The faceted dolphin for light backgrounds, kept for the slide and the flyer |
| `assets/favicon.png`, `assets/og-image.png` | Browser icon and link preview image |
| `robots.txt`, `sitemap.xml`, `llms.txt` | Discoverability for search engines and AI assistants |

## Brand

The logo files come from the group folder in Google Drive (`Projetos/AI Safety/Logo/Final (Faceted)`, version v2). Colours: green #2E8B6A, blue #1D5C96, mint #9FDDC2, light blue #9CC9F0, dark #0B1720, light #F2F7F7. Font: Plus Jakarta Sans, 800 for headings and 500 for text. The hero follows the decided site banner (`ai-safety-aarhus-site-banner-v2`): dark background, mint tagline and green pill button. The header uses the lockup as PNG, because an SVG loaded as an image cannot use the web font. The dolphin comes from the Aarhus University seal and the logo README asks to confirm its public use with studerende@au.dk.

## Sign-Up Form

The page links to a Google Form owned by the organiser's Google account. It asks for name, email, what the person would like to learn about or discuss and consent to store the name and email. The answers stay in that account.

## Print Material

The `print/` folder holds the sources of the A3 flyer and the 16:9 slide, both with a QR code to the site. `qr-site.svg` and `qr-site.png` encode https://aisafetyaarhus.github.io. `node print/render.mjs` renders `ai-safety-aarhus-flyer-A3.pdf`, a preview PNG and `ai-safety-aarhus-slide.png` with the Chrome that listens on port 9334. The slide PPTX is built from that PNG with python-pptx. The generated files are not in the repository: they are kept in the group folder in Google Drive (`Projetos/AI Safety/Divulgação`).

## Run Locally

Open `index.html` in a browser, or serve the folder with `python3.12 -m http.server 8000` and open http://localhost:8000.

## Publish

Push to the `main` branch of the `aisafetyaarhus/aisafetyaarhus.github.io` repository. GitHub Pages serves the root of `main`.
