"""Write the entries in data/reports.json into reports.html.

Run from the repository root:  python3 scripts/build_reports.py
The script replaces everything between the reports:start and reports:end
markers in reports.html, so edit the JSON file, not the generated HTML.

Each report needs "title", "authors" (people as "Surname, I." or an
organization's full name), "year", "topics" (matching the filter buttons)
and "url" (where the author or publisher makes the report available).
Optional: "publisher" (when different from the author), "type", "language"
and "note" (a short line such as which languages summaries come in).
Reports are listed newest first, then by first author.
"""
import html
import json
import pathlib

from build_literature import ICON, authors_apa

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "reports.json"
PAGE = ROOT / "reports.html"
START, END = "<!-- reports:start -->", "<!-- reports:end -->"


def entry(e):
    esc = html.escape
    cite = f'{esc(authors_apa(e["authors"]))} ({esc(str(e["year"]))}).'
    if e.get("publisher"):
        cite += f' {esc(e["publisher"])}.'
    meta = " · ".join(x for x in (e.get("type", "Report"), e.get("language"), e.get("note")) if x)
    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in e["topics"])
    label = esc(f'Open “{e["title"]}” (opens in a new tab)', quote=True)
    return (f'<article class="entry publication" data-type="{esc("|".join(e["topics"]), quote=True)}">{ICON}'
            f'<div><h3>{esc(e["title"])}</h3><p class="cite">{cite}</p><p class="meta">{esc(meta)}</p></div>'
            f'<div class="tags">{tags}</div>'
            f'<a class="button visit" href="{esc(e["url"], quote=True)}" target="_blank" rel="noopener" '
            f'aria-label="{label}">Open report <span aria-hidden="true">↗</span></a></article>')


def main():
    items = json.loads(DATA.read_text(encoding="utf-8"))
    items.sort(key=lambda e: (-int(e["year"]), e["authors"][0].lower(), e["title"].lower()))
    page = PAGE.read_text(encoding="utf-8")
    a, b = page.index(START) + len(START), page.index(END)
    PAGE.write_text(page[:a] + "".join(entry(e) for e in items) + page[b:], encoding="utf-8")
    print(f"Wrote {len(items)} entries to {PAGE.name}")


if __name__ == "__main__":
    main()
