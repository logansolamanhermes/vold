#!/usr/bin/env python3
"""Deep-skin layout skeletons (v2.0, 11 Dec 2026).

Applied by tools/build_pages.py to every rendered identity page, and
once (by deepskin_run.py) to the three static Venture Builder pages,
which build_pages.py does not regenerate. Pure string surgery on the
baked HTML: the sidebar nav, TOC and masthead blocks are moved, never
rebuilt, so nav entries, crumbs, pager, search index and all article
content (including Module 3 figures) are byte-identical apart from
their new position in the document.

Variants (one per brand, no two alike):
  vold      monolith  — off-canvas drawer nav; TOC becomes a bottom index strip
  kinetikk  telemetry — TOC becomes a horizontal strip above the article;
                        a meter rail (palette / volume / type readouts) is
                        added as a third grid column
  aethern   airy      — sidebar nav becomes a horizontal hairline strip
                        under the masthead; TOC moves to the foot, centred
  monolitha ledger    — sidebar nav becomes a numbered ledger grid across
                        the top of the article; masthead gains a FILED stamp
  stratax   dashboard — sidebar stays as a narrow icon rail (CSS);
                        a thermal gauge bar is added under the masthead
"""
import re

BRANDS = {
    "vold": dict(display="VØLD", mantra="SEALED.",
                 palette=[("Glacial Black", "#0B0B0B"), ("Storm Slate", "#5A626A"),
                          ("Signal Orange", "#FF4500")]),
    "kinetikk": dict(display="KINETIKK", mantra="ARTICULATED.",
                     palette=[("Carbon", "#141414"), ("Titanium", "#8E9299"),
                              ("Volt Yellow", "#DFFF00")]),
    "aethern": dict(display="AETHERN", mantra="WELDED.",
                    palette=[("Mist", "#EAEAEA"), ("Obsidian", "#121212"),
                             ("Ice Blue", "#7FB3D5")]),
    "monolitha": dict(display="MONOLITHA", mantra="IMMOVABLE.",
                      palette=[("Basalt", "#0D0D0D"), ("Ash", "#8C8C8C"),
                               ("Alpine Red", "#D92B2B")]),
    "stratax": dict(display="STRATAX", mantra="MAPPED.",
                    palette=[("Deep Navy", "#101820"), ("Slate", "#55606B"),
                             ("Thermal Crimson", "#E03C31")]),
}

VARIANT = {"vold": "monolith", "kinetikk": "telemetry", "aethern": "airy",
           "monolitha": "ledger", "stratax": "dashboard"}


def _extract(html, pattern, name):
    m = re.search(pattern, html, flags=re.S)
    assert m, f"skeleton: {name} block not found"
    assert len(re.findall(pattern, html, flags=re.S)) == 1, f"skeleton: {name} not unique"
    return m.group(0)


def _inner(sidebar):
    """Contents of the <aside class="sidebar"> block, minus its own tags."""
    inner = re.sub(r'^<aside[^>]*>', '', sidebar, count=1, flags=re.S)
    inner = re.sub(r'</aside>\s*$', '', inner, count=1, flags=re.S)
    assert '<div id="navlist">' in inner and '<div class="sys">' in inner
    return inner.strip()


MODULE_NAV = [
    ("10", "Factory Sourcing Matrix", "10-factory-sourcing", "10-factory-sourcing.html"),
    ("11", "Launch Budget & Financial Projection", "11-launch-budget", "11-launch-budget.html"),
    ("12", "Go-To-Market Roadmap", "12-gtm-roadmap", "12-gtm-roadmap.html"),
]


def add_venture_nav(html, brand, slug):
    """Restore the Venture Builder nav group + SITE nav entries + the
    §09 -> Module 2 pager link that build_pages.py's 10-page PAGES list
    does not generate (the retrofit added them by page surgery; a plain
    rebuild would silently drop them — this keeps CI rebuilds whole).
    Idempotent: no-ops when the group is already present."""
    import html as _html
    import json
    if 'grouplabel">Venture Builder' in html:
        return html
    items = "".join(
        f'<li><a href="{href}"' + (' class="active"' if slug == _s else "") + '>'
        f'<span class="num">{num}</span>'
        f"<span>{_html.escape(title)}</span></a></li>"
        for num, title, _s, href in MODULE_NAV)
    group = (f'<div class="navgroup"><div class="grouplabel">Venture Builder</div>'
             f'<ul class="navlist">{items}</ul></div>')
    m = re.search(r"</ul></div></div>(\s*)<div class=\"sys\">", html)
    assert m, "add_venture_nav: navlist/sys pattern not found"
    html = html[:m.start()] + "</ul></div>" + group + "</div>" + m.group(1) + '<div class="sys">' + html[m.end():]
    # window.SITE nav entries
    m2 = re.search(r"window\.SITE = (\{.*?\});</script>", html, flags=re.S)
    assert m2, "add_venture_nav: window.SITE not found"
    site = json.loads(m2.group(1))
    have = {e["num"] for e in site["nav"]}
    for num, title, s, href in MODULE_NAV:
        if num not in have:
            site["nav"].append({"num": num, "title": title, "slug": s,
                                "href": href, "group": "Venture Builder"})
    html = html[:m2.start(1)] + json.dumps(site, ensure_ascii=False) + html[m2.end(1):]
    # §09 pager: next must point at Module 2
    if slug == "09-digital-social":
        nxt = ('<a class="next" href="10-factory-sourcing.html"><span class="dir">Next →</span>'
               '<span class="t">Factory Sourcing Matrix</span></a>')
        html = html.replace('<a class="empty"></a>', nxt, 1)
    return html


def _meter_rail(brand):
    b = BRANDS[brand]
    sw = "".join(
        f'<div class="swatchrow"><i style="background:{hex}"></i><span>{name} · {hex}</span></div>'
        for name, hex in b["palette"])
    bars = "".join(
        f'<div class="meter"><div class="mlabel"><span>{label}</span><span>{pct}</span></div>'
        f'<div class="mbar"><i class="{"volt" if i == 0 else ""}" style="width:{w}%"></i></div></div>'
        for i, (label, pct, w) in enumerate(
            [("LOW · DOMINANT", "90 / 10", 90), ("MEDIUM", "60 / 30 / 10", 60),
             ("HIGH · ACCENT", "80 / 20", 80)]))
    return (f'<aside class="meter-rail" aria-label="Telemetry">'
            f'<h4>Telemetry — {b["display"]}</h4>'
            f'<div class="meter"><div class="mlabel"><span>MANTRA</span><span>{b["mantra"]}</span></div></div>'
            f'{sw}'
            f'<h4 style="margin-top:18px">Brand volume</h4>{bars}'
            f'<div class="meter"><div class="mnote">Display Archivo 800 · Mono IBM Plex Mono · '
            f'Compact 14.5 px / 1.55.</div></div></aside>')


def _gauge_bar():
    return ('<div class="gauge-bar" aria-hidden="true"><span class="glabel">THERMAL</span>'
            '<span class="gtrack"><i></i><i></i><i></i><i></i></span>'
            '<span class="gvals">LOW 90/10 · MEDIUM 60/30/10 · HIGH 80/20</span></div>')


def apply_skeleton(html, brand):
    variant = VARIANT[brand]
    b = BRANDS[brand]
    sidebar = _extract(html, r'<aside class="sidebar" id="sidebar".*?</aside>', "sidebar")
    toc = _extract(html, r'<nav class="toc" id="toc".*?</nav>', "toc")
    # body class
    html = re.sub(r'<body data-root=""', f'<body class="skel-{variant}" data-root=""', html, count=1)
    assert 'class="skel-' in html, "skeleton: body class not applied"

    if variant == "monolith":
        # sidebar -> off-canvas drawer after </main>; TOC -> bottom strip after </main>
        html = html.replace(sidebar, "", 1)
        html = html.replace(toc, "", 1)
        html = html.replace("</main>", f"</main>\n  {toc}\n  {sidebar}", 1)
    elif variant == "telemetry":
        # TOC -> horizontal strip at the top of .col; meter rail after </main>
        html = html.replace(toc, "", 1)
        html = html.replace('<div class="crumbs" id="crumbs">',
                            f"{toc}\n      <div class=\"crumbs\" id=\"crumbs\">", 1)
        html = html.replace("</main>", f"</main>\n  {_meter_rail(brand)}", 1)
    elif variant == "airy":
        # sidebar -> horizontal topstrip under masthead; TOC -> foot of <main>
        inner = _inner(sidebar)
        topstrip = (f'<nav class="topstrip" id="sidebar" aria-label="Guidelines navigation">'
                    f"{inner}</nav>")
        html = html.replace(sidebar, "", 1)
        html = html.replace("</header>", f"</header>\n\n{topstrip}", 1)
        html = html.replace(toc, "", 1)
        html = html.replace("</main>", f"  {toc}\n</main>", 1)
    elif variant == "ledger":
        # sidebar -> ledger grid at top of .col; FILED stamp in masthead
        inner = _inner(sidebar)
        ledger = (f'<nav class="ledger-nav" id="sidebar" aria-label="Guidelines navigation">'
                  f"{inner}</nav>")
        html = html.replace(sidebar, "", 1)
        html = html.replace('<div class="crumbs" id="crumbs">',
                            f"{ledger}\n      <div class=\"crumbs\" id=\"crumbs\">", 1)
        stamp = (f'<span class="stamp">FILED · {b["mantra"]}</span>')
        html = html.replace("</header>", f"  {stamp}\n</header>", 1)
    elif variant == "dashboard":
        # sidebar stays as icon rail; thermal gauge bar under masthead
        html = html.replace("</header>", f"</header>\n\n{_gauge_bar()}", 1)
    else:  # pragma: no cover
        raise ValueError(variant)
    return html
