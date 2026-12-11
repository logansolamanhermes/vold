#!/usr/bin/env python3
"""Emit the static HTML shells for the VØLD guidelines (plain HTML, no build step).
Run: python3 tools/build_pages.py  — rewrites the ten .html shells at repo root."""
import json, pathlib, textwrap

ROOT = pathlib.Path(__file__).resolve().parent.parent

PAGES = [
    ("index",           "00", "Overview & Contents",      "System Architecture"),
    ("01-brand-mission", "01", "Brand Mission & Behavior",  "Doctrine"),
    ("02-logo-slash",   "02", "Logo & The Slash Icon",    "Doctrine"),
    ("03-graphic-ingredients", "03", "Graphic Ingredients", "Visual System"),
    ("04-typography",    "04", "Typography & Hierarchy",    "Visual System"),
    ("05-color-volume",  "05", "Color & Brand Volume",      "Visual System"),
    ("06-photography",   "06", "Photography & Art Direction", "Art Direction"),
    ("07-motion-broadcast", "07", "Motion & Broadcast",     "Art Direction"),
    ("08-apparel-labeling", "08", "Apparel & Labeling",     "Production"),
    ("09-digital-social", "09", "Digital, Social & Co-Branding", "Production"),
]

HEAD = """<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} – VØLD® Brand Identity Guidelines</title>
<meta name="description" content="VØLD® Brand Identity Guidelines — {num} {title}. SEALED.">
<meta name="color-scheme" content="light dark">
<meta property="og:title" content="{num} {title} — VØLD®">
<meta property="og:description" content="Brand identity guidelines: doctrine, typography, color volume, motion, apparel and digital standards.">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/vold.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpolygon points='22,4 28,4 10,28 4,28' fill='%230b0b0b'/%3E%3C/svg%3E">
</head>
<body data-root="" data-page="{slug}" data-title="{title}">
<a class="skip" href="#article">Skip to content</a>

<header class="masthead">
  <button class="burger" id="burger" aria-label="Open navigation"></button>
  <a class="brand" id="brand" href="index.html">VØLD<span class="reg">®</span></a>
  <nav class="top" id="topnav" aria-label="Primary"></nav>
  <button class="searchbtn" id="searchbtn" aria-label="Search documentation">
    <span>Search guidelines…</span><kbd>CTRL K</kbd>
  </button>
  <div id="socials" style="display:flex;gap:2px"></div>
</header>

<div class="shell">
  <aside class="sidebar" id="sidebar" aria-label="Guidelines navigation">
    <div id="navlist"></div>
    <div class="sys">
      <span class="syslabel">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.4v2.6M12 19v2.6M2.4 12H5M19 12h2.6M5.2 5.2l1.9 1.9M16.9 16.9l1.9 1.9M18.8 5.2l-1.9 1.9M7.1 16.9l-1.9 1.9"/></svg>
        System
      </span>
      <span class="seg" role="group" aria-label="Theme">
        <button data-set-theme="light" aria-label="Light volume" aria-pressed="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.4v2.6M12 19v2.6M2.4 12H5M19 12h2.6M5.2 5.2l1.9 1.9M16.9 16.9l1.9 1.9M18.8 5.2l-1.9 1.9M7.1 16.9l-1.9 1.9"/></svg></button>
        <button data-set-theme="dark" aria-label="Dark volume" aria-pressed="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M20.5 14.6A8.6 8.6 0 1 1 9.4 3.5a7 7 0 0 0 11.1 11.1z"/></svg></button>
      </span>
    </div>
  </aside>

  <main class="main">
    <div class="col">
      <div class="crumbs" id="crumbs"></div>
      <article class="article" id="article">
        <p class="lede">Loading <code>content/{slug}.md</code>…</p>
        <noscript><div class="note warn"><span class="notelabel">JavaScript required</span>
        <p>These pages render their Markdown source at runtime. Enable JavaScript, or read
        <code>content/{slug}.md</code> directly in the repository.</p></div></noscript>
      </article>
      <div class="pager" id="pager"></div>
      <div class="pagefoot" id="pagefoot"></div>
    </div>

    <nav class="toc" id="toc" aria-label="On this page">
      <div class="toclabel">On this page</div>
      <ol id="toclist"></ol>
      <div class="tocfoot" id="tocfoot">
        <a href="https://github.com/logansolamanhermes/vold/issues/new?labels=feedback" target="_blank" rel="noopener">Question? Give us feedback →</a>
        <a href="https://github.com/logansolamanhermes/vold/blob/main/ASSETS.md" target="_blank" rel="noopener">Artwork register ↗</a>
        <a href="https://github.com/logansolamanhermes/vold" target="_blank" rel="noopener">Repository ↗</a>
      </div>
    </nav>
  </main>
</div>

<div class="searchwrap" id="searchwrap" data-open="false" role="dialog" aria-modal="true" aria-label="Search guidelines">
  <div class="searchbox">
    <div class="field">
      <input id="searchinput" type="search" placeholder="Search guidelines, terms, specs…" autocomplete="off" spellcheck="false">
      <span class="esc">ESC</span>
    </div>
    <div class="results" id="results"></div>
    <div class="searchfoot"><span>↑ ↓ navigate</span><span>↵ open</span><span>esc close</span><span style="margin-left:auto">VØLD® Index</span></div>
  </div>
</div>

<script src="assets/js/marked.min.js"></script>
<script src="assets/js/purify.min.js"></script>
<script src="assets/js/vold.js"></script>
</body>
</html>
"""

for slug, num, title, group in PAGES:
    html = HEAD.format(slug=slug, num=num, title=title)
    (ROOT / f"{slug}.html").write_text(html, encoding="utf-8")

nav = [{"num": n, "title": t, "slug": s, "href": f"{s}.html", "group": g} for s, n, t, g in PAGES]
cfg = {
    "title": "VØLD® Brand Identity Guidelines",
    "mantra": "SEALED.",
    "version": "SYSTEM v1.0",
    "copyright": "2026 VØLD®. All geometry reserved.",
    "editBase": "https://github.com/logansolamanhermes/vold/edit/main/content/",
    "feedback": "https://github.com/logansolamanhermes/vold/issues/new?labels=feedback",
    "header": [
        {"label": "About", "href": "01-brand-mission.html"},
        {"label": "Contact", "href": "mailto:brand@vold.example"},
    ],
    "socials": [
        {"icon": "github", "href": "https://github.com/logansolamanhermes/vold", "label": "GitHub"},
        {"icon": "discord", "href": "https://discord.com", "label": "Discord"},
    ],
    "nav": nav,
}
(ROOT / "content" / "_config.json").write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
print("wrote", len(PAGES), "pages + content/_config.json")
