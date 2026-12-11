# VØLD® — Brand Standards

Static, dependency-free documentation framework for the VØLD® brand identity — an
architectural GORE-TEX outerwear house. Modelled on the Nextra docs template shell,
rebuilt in plain HTML and CSS: no build step, no framework runtime, no npm install.

**Live:** https://logansolamanhermes.github.io/vold/

## Surfaces

| Path | Surface | Purpose |
|---|---|---|
| `/` | Standards (light) | Introduction, setup, and sections 01–04 as rules |
| `/brand/` | Manual sheet (dark) | Print-faithful plate presentation of the four sections |

## Sections

- **00** Introduction · Getting started
- **01** Logo construction — 12° axis on a 4×4 unit grid, clear space, minimum sizes, misuse
- **02** Color palette — Glacial Black `#0B0B0B`, Storm Slate `#5A626A`, Signal Orange `#FF4500`
- **03** Typography — Neue Haas Grotesk specimen, scale, setting rules
- **04** Woven garment neck label — 40 × 20 mm damask spec, placement

## Structure

```
index.html            Introduction
getting-started.html  Setup, structure, deploy
logo.html             01 Logo construction
color.html            02 Color palette
typography.html       03 Typography
label.html            04 Woven neck label
brand/index.html      Manual sheet — all four plates
404.html              Fallback page
assets/css/base.css   Tokens, reset, utilities
assets/css/docs.css   Light documentation shell
assets/css/brand.css  Dark manual sheet
assets/js/docs.js     Rail toggle, scroll spy, copy buttons
```

## Run

```bash
python3 -m http.server 8000
open http://localhost:8000/
```

## Editing

All colour, spacing and type values are custom properties in `assets/css/base.css`.
The left rail is duplicated in each document — a link added to one page must be added
to all of them. Adding a page means copying `logo.html` and editing five blocks
(title, crumb, head, docnav, rail).

## Status

**Framework: complete** — shell, tokens, components, responsive behaviour, print stylesheet.
**Content: pending** — copy beyond the outlines, approved artwork, physical label specs,
photography. Every mark shown is a construction study, not final artwork.

Neue Haas Grotesk is licensed and **not** included. The CSS stack falls back to
Helvetica Neue → Arial. CMYK values are indicative; request a drawdown before print.
