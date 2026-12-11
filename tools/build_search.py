#!/usr/bin/env python3
"""Index the Markdown sources in content/ into content/_search.json.
Run: python3 tools/build_search.py  (wired into the deploy workflow)"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "content" / "_config.json").read_text(encoding="utf-8"))

def strip_md(text: str) -> str:
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"[\*_`>|#\-]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

entries = []
for item in CFG["nav"]:
    md = ROOT / "content" / f"{item['slug']}.md"
    if not md.exists():
        continue
    raw = md.read_text(encoding="utf-8")
    body = re.sub(r"^---\n.*?\n---\n", "", raw, flags=re.S)
    # per-page read time ~ 200 wpm for the body
    words = len(strip_md(body).split())
    entries.append({
        "minutes": max(1, round(words / 200)),
        "num": item["num"],
        "title": item["title"],
        "slug": item["slug"],
        "href": item.get("href", item["slug"] + ".html"),
        "group": item.get("group", ""),
        "desc": strip_md(body)[:90],
        "text": strip_md(body),
    })

(ROOT / "content" / "_search.json").write_text(
    json.dumps(entries, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
)
print(f"indexed {len(entries)} pages -> content/_search.json")
