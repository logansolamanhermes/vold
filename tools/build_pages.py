#!/usr/bin/env python3
"""Build the VØLD guidelines as PURE static HTML (v1.2).

Run:  python3 tools/build_search.py && python3 tools/build_pages.py
Rewrites the ten .html pages at repo root with the full rendered content
baked in — no runtime fetch of content/_config.json, content/*.md or
content/_search.json is needed to render a page.

Why: GitHub Pages was serving the site with its legacy (Jekyll) branch
deployment as well as the Actions deployment. Jekyll drops every
underscore-prefixed file, so content/_config.json 404'd on the live site
and vold.js replaced the whole article with "Could not read
content/_config.json". Pure HTML + .nojekyll removes that failure mode:
a page renders fully with JavaScript disabled, and with any fetch failing.

The Markdown sources in content/ remain the source of truth; this script
is the only renderer. It uses the Python standard library only, so the
GitHub Actions workflow needs no extra install step.

Markdown constructs supported (everything used in content/*.md):
headings, paragraphs, unordered/ordered lists, GFM tables, blockquotes,
inline **bold**, *italic* and `code`, [text](url) links, and raw HTML
blocks (passed through verbatim). <div class="figslot" data-asset="X">
is replaced at build time by <img src="assets/img/X"> when that file
exists in assets/img/; otherwise the placeholder div is kept. A table
cell that names exactly one image file in assets/img/ (the Artwork
Register) is rendered as a linked thumbnail <img> of that file, with
the filename kept as a small caption underneath — a filename is never
shown on its own where an image can be shown instead.
"""
import html as _html
import json
import pathlib
import re
from skeleton import apply_skeleton, add_venture_nav  # deep-skin v2.0 layout

BRAND_SLUG = "vold"

ROOT = pathlib.Path(__file__).resolve().parent.parent

PAGES = [
    ("index", "00", "Overview & Contents", "System Architecture"),
    ("01-brand-mission", "01", "Brand Mission & Behavior", "Doctrine"),
    ("02-logo-slash", "02", "Logo & The Slash Icon", "Doctrine"),
    ("03-graphic-ingredients", "03", "Graphic Ingredients", "Visual System"),
    ("04-typography", "04", "Typography & Hierarchy", "Visual System"),
    ("05-color-volume", "05", "Color & Brand Volume", "Visual System"),
    ("06-photography", "06", "Photography & Art Direction", "Art Direction"),
    ("07-motion-broadcast", "07", "Motion & Broadcast", "Art Direction"),
    ("08-apparel-labeling", "08", "Apparel & Labeling", "Production"),
    ("09-digital-social", "09", "Digital, Social & Co-Branding", "Production"),
]

CFG = {
    "title": "VØLD® Brand Identity Guidelines",
    "mantra": "SEALED.",
    "version": "SYSTEM v2.0",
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
    "nav": [
        {"num": n, "title": t, "slug": s, "href": f"{s}.html", "group": g}
        for s, n, t, g in PAGES
    ],
}

ICONS = {
    "github": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 .5a11.5 11.5 0 0 0-3.64 22.4c.58.1.79-.25.79-.55v-2c-3.2.7-3.87-1.4-3.87-1.4-.52-1.34-1.28-1.7-1.28-1.7-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.7 0-1.26.45-2.29 1.19-3.1-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.18 1.18a10.9 10.9 0 0 1 5.79 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.12 3.05.74.81 1.18 1.84 1.18 3.1 0 4.43-2.69 5.4-5.25 5.69.41.36.78 1.06.78 2.14v3.17c0 .3.21.66.8.55A11.5 11.5 0 0 0 12 .5z"/></svg>',
    "discord": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M20.3 4.4A19.8 19.8 0 0 0 15.4 3c-.2.4-.5.9-.6 1.3a14.6 14.6 0 0 0-4.3 0C10.3 3.9 10 3.4 9.8 3a19.7 19.7 0 0 0-4.9 1.4C1.7 9 .7 13.5 1.2 17.9A19.9 19.9 0 0 0 7.2 21c.5-.6.9-1.3 1.2-2-.7-.3-1.3-.6-1.9-1 .2-.1.3-.3.5-.4a14.2 14.2 0 0 0 12 0l.5.4c-.6.4-1.3.7-1.9 1 .4.7.8 1.4 1.2 2a19.9 19.9 0 0 0 6-3.1c.6-5.1-.9-9.5-4.5-13.5zM8.4 15.3c-1.2 0-2.1-1.1-2.1-2.4s.9-2.4 2.1-2.4c1.2 0 2.2 1.1 2.1 2.4 0 1.3-.9 2.4-2.1 2.4zm7.2 0c-1.2 0-2.1-1.1-2.1-2.4s.9-2.4 2.1-2.4c1.2 0 2.2 1.1 2.1 2.4 0 1.3-.9 2.4-2.1 2.4z"/></svg>',
}


def slugify(s: str) -> str:
    out = s.lower().strip()
    out = re.sub(r"[®™©]", "", out)
    out = re.sub(r"[*_`~]", "", out)
    out = out.replace("&amp;", "and")
    out = re.sub(r"[^a-z0-9\u00c0-\u024f\s-]", "", out)
    out = re.sub(r"\s+", "-", out)
    out = re.sub(r"-+", "-", out).strip("-")
    return out or "section"


def _esc(s: str) -> str:
    return _html.escape(s, quote=False)


def inline(text: str) -> str:
    """Render inline Markdown in a text fragment (no block HTML)."""
    codes = {}

    def stash(m):
        key = f"\x00{len(codes)}\x00"
        codes[key] = "<code>" + _html.escape(m.group(1), quote=False) + "</code>"
        return key

    text = re.sub(r"`([^`\n]+)`", stash, text)
    text = _esc(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)\s]+)\)",
        lambda m: f'<a class="inline" href="{m.group(2)}">{m.group(1)}</a>',
        text,
    )
    for key, val in codes.items():
        text = text.replace(key, val)
    return text


def _figslots(html_block: str) -> str:
    """Replace figslot placeholders with the real <img> when the file exists."""

    def repl(m):
        attrs, inner = m.group(1), m.group(2).strip()
        asset = re.search(r'data-asset="([^"]+)"', attrs)
        if not asset:
            return m.group(0)
        name = asset.group(1)
        if not (ROOT / "assets" / "img" / name).exists():
            return m.group(0)
        tone = re.search(r'data-tone="([^"]+)"', attrs)
        tone_attr = f' data-tone="{tone.group(1)}"' if tone else ""
        alt = _html.escape(re.sub(r"\s+", " ", inner), quote=True)
        return (
            f'<img src="assets/img/{name}" alt="{alt}"'
            f" loading=\"lazy\" decoding=\"async\"{tone_attr}>"
        )

    return re.sub(
        r'<div class="figslot"([^>]*)>(.*?)</div>', repl, html_block, flags=re.S
    )


def _asset_cell(cell: str) -> str:
    """If a table cell is exactly one image filename in assets/img/,
    render it as a linked thumbnail plus the filename as caption."""
    m = re.fullmatch(r"`([^`]+\.(?:svg|jpg|jpeg|png))`", cell.strip())
    if not m:
        return None
    name = m.group(1)
    if not (ROOT / "assets" / "img" / name).exists():
        return None
    return (
        f'<a class="thumblink" href="assets/img/{name}">'
        f'<img class="thumb" src="assets/img/{name}" alt="{name}"'
        f' loading="lazy" decoding="async"></a>'
        f'<span class="thumbname"><code>{name}</code></span>'
    )


def _table_cells(line: str):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    return cells


def _is_separator(line: str) -> bool:
    cells = _table_cells(line)
    return bool(cells) and all(re.match(r"^:?-{2,}:?$", c) for c in cells)


def md_to_html(body: str) -> str:
    lines = body.split("\n")
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        # Raw HTML block: runs until a blank line.
        if line.lstrip().startswith("<"):
            block = [line]
            i += 1
            while i < len(lines) and lines[i].strip():
                block.append(lines[i])
                i += 1
            out.append(_figslots("\n".join(block)))
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", line)
        if m:
            level, text = len(m.group(1)), m.group(2).strip()
            hid = slugify(re.sub(r"<[^>]+>", "", text))
            out.append(
                f'<h{level} id="{hid}">{inline(text)}'
                f'<a class="anchor" href="#{hid}" aria-label="Link to { _html.escape(re.sub(chr(60) + "[^>]+>", "", text), quote=True)}">#</a></h{level}>'
            )
            i += 1
            continue
        if line.startswith("|") and i + 1 < len(lines) and _is_separator(lines[i + 1]):
            header = _table_cells(line)
            aligns = []
            for c in _table_cells(lines[i + 1]):
                if c.startswith(":") and c.endswith(":"):
                    aligns.append(' style="text-align:center"')
                elif c.endswith(":"):
                    aligns.append(' style="text-align:right"')
                elif c.startswith(":"):
                    aligns.append(' style="text-align:left"')
                else:
                    aligns.append("")
            rows = []
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(_table_cells(lines[i]))
                i += 1
            th = "".join(
                f"<th{a}>{inline(c)}</th>" for c, a in zip(header, aligns)
            )

            def _cell(c):
                thumb = _asset_cell(c)
                return thumb if thumb is not None else inline(c)

            tr = "".join(
                "<tr>"
                + "".join(
                    f"<td{a}>{_cell(c)}</td>"
                    for c, a in zip(row, aligns)
                )
                + "</tr>"
                for row in rows
            )
            out.append(f"<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>")
            continue
        if line.startswith("> "):
            paras = []
            while i < len(lines) and lines[i].startswith("> "):
                paras.append(inline(lines[i][2:].strip()))
                i += 1
            out.append(
                "<blockquote>" + "".join(f"<p>{p}</p>" for p in paras) + "</blockquote>"
            )
            continue
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:].strip())}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        if re.match(r"^\d+\.\s", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s", lines[i]):
                items.append(f"<li>{inline(re.sub(r'^\\d+\\.\\s', '', lines[i]))}</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue
        # Paragraph: consecutive plain lines joined with a space.
        parts = [line.strip()]
        i += 1
        while (
            i < len(lines)
            and lines[i].strip()
            and not lines[i].lstrip().startswith("<")
            and not re.match(r"^#{1,3}\s", lines[i])
            and not lines[i].startswith(("|", "> ", "- "))
            and not re.match(r"^\d+\.\s", lines[i])
        ):
            parts.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(parts))}</p>")
    return "\n".join(out)


def _strip_tags(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s).replace("#", "").strip()


def render_page(slug, num, title, group, cfg, search_json):
    md_path = ROOT / "content" / f"{slug}.md"
    raw = md_path.read_text(encoding="utf-8")
    meta = {}
    body = raw
    m = re.match(r"^---\n(.*?)\n---\n", raw, flags=re.S)
    if m:
        for ln in m.group(1).split("\n"):
            if ":" in ln:
                k, v = ln.split(":", 1)
                meta[k.strip()] = v.strip()
        body = raw[m.end():]
    article = md_to_html(body)
    # Lede: first paragraph after the H1.
    h1_end = article.find("</h1>")
    if h1_end != -1:
        p_at = article.find("<p>", h1_end)
        if p_at != -1:
            article = article[:p_at] + '<p class="lede">' + article[p_at + 3:]
    # NOTE (11 Dec 2026): H1/TOC text comes out of md_to_html already entity-escaped
    # (e.g. "&" -> "&amp;"), so unescape BEFORE _html.escape re-escapes it downstream,
    # otherwise titles/crumbs render as "&amp;amp;" (double-escape bug found live 11 Dec 2026).
    h1_text = _html.unescape(_strip_tags(re.search(r"<h1[^>]*>(.*?)</h1>", article, flags=re.S).group(1)))
    page_title = h1_text or meta.get("title", title)

    # TOC from h2/h3.
    toc_items = []
    for hm in re.finditer(r'<h([23]) id="([^"]+)">(.*?)</h[23]>', article, flags=re.S):
        lvl, hid, inner = hm.group(1), hm.group(2), _html.unescape(_strip_tags(hm.group(3)))
        toc_items.append(
            f'<li class="lvl{lvl}"><a href="#{hid}">{_html.escape(inner)}</a></li>'
        )
    toc_html = (
        "".join(toc_items) if toc_items else ""
    )

    # Sidebar nav, grouped in first-appearance order.
    groups, order = {}, []
    for item in cfg["nav"]:
        g = item["group"]
        if g not in groups:
            groups[g] = []
            order.append(g)
        groups[g].append(item)
    nav_html = ""
    for g in order:
        lis = "".join(
            f'<li><a href="{it["href"]}"'
            + (' class="active"' if it["slug"] == slug else "")
            + f'><span class="num">{it["num"]}</span><span>{_html.escape(it["title"])}</span></a></li>'
            for it in groups[g]
        )
        nav_html += f'<div class="navgroup"><div class="grouplabel">{_html.escape(g)}</div><ul class="navlist">{lis}</ul></div>'

    top_html = "".join(
        f'<a href="{l["href"]}"'
        + (' target="_blank" rel="noopener" class="ext"' if l["href"].startswith("http") else "")
        + f'>{_html.escape(l["label"])}</a>'
        for l in cfg["header"]
    )
    soc_html = "".join(
        f'<a class="iconlink" href="{s["href"]}" target="_blank" rel="noopener" aria-label="{_html.escape(s["label"])}">{ICONS.get(s["icon"], "")}</a>'
        for s in cfg["socials"]
    )

    nav = cfg["nav"]
    idx = next(k for k, n in enumerate(nav) if n["slug"] == slug)
    prev = nav[idx - 1] if idx > 0 else None
    nxt = nav[idx + 1] if idx < len(nav) - 1 else None
    pager = (
        (f'<a class="prev" href="{prev["href"]}"><span class="dir">← Previous</span><span class="t">{_html.escape(prev["title"])}</span></a>' if prev else '<a class="empty"></a>')
        + (f'<a class="next" href="{nxt["href"]}"><span class="dir">Next →</span><span class="t">{_html.escape(nxt["title"])}</span></a>' if nxt else '<a class="empty"></a>')
    )
    foot_links = ""
    if meta.get("file"):
        foot_links += f'<a href="{cfg["editBase"]}{meta["file"]}" target="_blank" rel="noopener">Edit this page</a>'
    if cfg.get("feedback"):
        foot_links += f'<a href="{cfg["feedback"]}" target="_blank" rel="noopener">Question? Give us feedback →</a>'
    foot = (
        f'<span>{_html.escape(meta.get("updated", ""))}</span>'
        f'<span class="footlinks">{foot_links}</span>'
        f'<div class="sitefoot"><span>© {_html.escape(cfg["copyright"])}</span>'
        f'<span class="sysver">{_html.escape(cfg["version"])}</span></div>'
    )
    crumbs = (
        f'<a href="index.html">{_html.escape(cfg["title"])}</a>'
        + (f'<span class="sep">/</span>{_html.escape(group)}' if group else "")
        + f'<span class="sep">/</span>{_html.escape(page_title)}'
    )
    cfg_json = json.dumps(cfg, ensure_ascii=False)
    search_json_text = search_json if search_json is not None else "[]"

    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_html.escape(page_title)} – VØLD® Brand Identity Guidelines</title>
<meta name="description" content="VØLD® Brand Identity Guidelines — {num} {title}. SEALED.">
<meta name="color-scheme" content="light dark">
<meta property="og:title" content="{num} {title} — VØLD®">
<meta property="og:description" content="Brand identity guidelines: doctrine, typography, color volume, motion, apparel and digital standards.">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;700;800;900&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/vold.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpolygon points='22,4 28,4 10,28 4,28' fill='%230b0b0b'/%3E%3C/svg%3E">
</head>
<body data-root="" data-page="{slug}" data-title="{_html.escape(title)}">
<a class="skip" href="#article">Skip to content</a>

<header class="masthead">
  <button class="burger" id="burger" aria-label="Open navigation"></button>
  <a class="brand" id="brand" href="index.html"><span class="slash" aria-hidden="true"></span><span>VØLD<span class="reg">®</span></span><span class="mantra">| SEALED.</span></a>
  <nav class="top" id="topnav" aria-label="Primary">{top_html}</nav>
  <button class="searchbtn" id="searchbtn" aria-label="Search documentation">
    <span>Search guidelines…</span><kbd>CTRL K</kbd>
  </button>
  <div id="socials" style="display:flex;gap:2px">{soc_html}</div>
</header>

<div class="shell">
  <aside class="sidebar" id="sidebar" aria-label="Guidelines navigation">
    <div id="navlist">{nav_html}</div>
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
      <div class="crumbs" id="crumbs">{crumbs}</div>
      <article class="article" id="article">
{article}
      </article>
      <div class="pager" id="pager">{pager}</div>
      <div class="pagefoot" id="pagefoot">{foot}</div>
    </div>

    <nav class="toc" id="toc" aria-label="On this page">
      <div class="toclabel">On this page</div>
      <ol id="toclist">{toc_html}</ol>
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

<script>window.SITE = {cfg_json};</script>
<script type="application/json" id="search-index">{search_json_text}</script>
<script src="assets/js/vold.js"></script>
</body>
</html>
"""


def main():
    search_path = ROOT / "content" / "_search.json"
    search_json = search_path.read_text(encoding="utf-8") if search_path.exists() else None
    for slug, num, title, group in PAGES:
        html = render_page(slug, num, title, group, CFG, search_json)
        html = apply_skeleton(html, BRAND_SLUG)
        html = add_venture_nav(html, BRAND_SLUG, slug)
        (ROOT / f"{slug}.html").write_text(html, encoding="utf-8")
    (ROOT / "content" / "_config.json").write_text(
        json.dumps(CFG, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"wrote {len(PAGES)} pure-HTML pages + content/_config.json")


if __name__ == "__main__":
    main()
