"""Write the entries in data/toolkits.json into toolkits.html.

Run from the repository root:  python3 scripts/build_toolkits.py
The script replaces everything between the toolkits:start and toolkits:end
markers in toolkits.html, so edit the JSON file, not the generated HTML.
"kind" must match one of the filter buttons (Toolkits, Guides, Templates,
Checklists, Resource Collections).
"""
import html
import json
import pathlib

from build_literature import ICON, authors_apa

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "toolkits.json"
PAGE = ROOT / "toolkits.html"
START, END = "<!-- toolkits:start -->", "<!-- toolkits:end -->"


def entry(e):
    who = authors_apa(e["authors"]) if e.get("authors") else e["publisher"]
    cite = f'{html.escape(who)} ({html.escape(str(e.get("year", "n.d.")))}).'
    if e.get("authors") and e.get("publisher"):
        cite += f' {html.escape(e["publisher"])}.'
    meta = " · ".join(x for x in (e["kind"].rstrip("s"), e.get("language"), e.get("format")) if x)
    label = html.escape(f'Open “{e["title"]}” (opens in a new tab)', quote=True)
    button = (f'<a class="button visit" href="{html.escape(e["url"], quote=True)}" target="_blank" '
              f'rel="noopener" aria-label="{label}">Open resource <span aria-hidden="true">↗</span></a>')
    return (f'<article class="entry publication" data-type="{html.escape(e["kind"], quote=True)}">{ICON}'
            f'<div><h3>{html.escape(e["title"])}</h3><p class="cite">{cite}</p>'
            f'<p class="meta">{html.escape(meta)}</p></div>'
            f'<div class="tags"><span class="tag">{html.escape(e["kind"])}</span></div>{button}</article>')


def main():
    items = json.loads(DATA.read_text(encoding="utf-8"))
    items.sort(key=lambda e: (-int(e.get("year", 0)), (e.get("authors") or [e.get("publisher", "")])[0].lower()))
    page = PAGE.read_text(encoding="utf-8")
    a, b = page.index(START) + len(START), page.index(END)
    PAGE.write_text(page[:a] + "".join(entry(e) for e in items) + page[b:], encoding="utf-8")
    print(f"Wrote {len(items)} entries to {PAGE.name}")


if __name__ == "__main__":
    main()
