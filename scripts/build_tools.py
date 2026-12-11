"""Write the entries in data/tools.json into the three practical tools pages.

Run from the repository root:  python3 scripts/build_tools.py

Every entry lives once in data/tools.json. Its "pages" field says which
page or pages it appears on, and which filter categories it gets on each:

    "pages": {"frameworks": ["Checklists"], "assessment": ["Organizational"]}

Page keys and the categories each one accepts are listed in PAGES below.
The script replaces everything between the tools:start and tools:end
markers in each page, so edit the JSON file, not the generated HTML.

Optional fields shown in the small grey line under the citation:
"instrument" (the tool's name when the entry links to an article),
"type", "language", "format" and "access".
"""
import html
import json
import pathlib
import sys

from build_literature import ICON, authors_apa

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "tools.json"
START, END = "<!-- tools:start -->", "<!-- tools:end -->"

PAGES = {
    "toolkits": ("toolkits.html", ["Toolkits", "Guides", "Templates", "Resource Collections"]),
    "frameworks": ("frameworks.html", ["Frameworks", "Models", "Checklists"]),
    "assessment": ("assessment.html", ["Individual", "Organizational", "System"]),
}


def singular(word):
    return word[:-1] if word.endswith("s") else word


def entry(e, page, categories):
    who = authors_apa(e["authors"]) if e.get("authors") else e["publisher"]
    cite = f'{html.escape(who)} ({html.escape(str(e.get("year", "n.d.")))}).'
    if e.get("authors") and e.get("publisher"):
        cite += f' {html.escape(e["publisher"])}.'
    if page == "assessment":
        first = (e.get("instrument"), e.get("type"))
    else:
        first = (e.get("instrument"), " / ".join(singular(c) for c in categories))
    meta = " · ".join(x for x in (*first, e.get("language"), e.get("format"), e.get("access")) if x)
    tags = "".join(f'<span class="tag">{html.escape(c)}</span>' for c in categories)
    label = html.escape(f'Open “{e["title"]}” (opens in a new tab)', quote=True)
    button = (f'<a class="button visit" href="{html.escape(e["url"], quote=True)}" target="_blank" '
              f'rel="noopener" aria-label="{label}">Open resource <span aria-hidden="true">↗</span></a>')
    return (f'<article class="entry publication" data-type="{html.escape("|".join(categories), quote=True)}">{ICON}'
            f'<div><h3>{html.escape(e["title"])}</h3><p class="cite">{cite}</p>'
            f'<p class="meta">{html.escape(meta)}</p></div>'
            f'<div class="tags">{tags}</div>{button}</article>')


def sort_key(e):
    year = e.get("year")
    first = (e.get("authors") or [e.get("publisher", "")])[0].lower()
    return (0, -year, first) if isinstance(year, int) else (1, 0, first)


def main():
    items = json.loads(DATA.read_text(encoding="utf-8"))
    problems = []
    for e in items:
        for page, cats in e.get("pages", {}).items():
            if page not in PAGES:
                problems.append(f'“{e["title"]}”: unknown page “{page}”')
            else:
                problems += [f'“{e["title"]}”: “{c}” is not a filter on {PAGES[page][0]}'
                             for c in cats if c not in PAGES[page][1]]
        if not e.get("pages"):
            problems.append(f'“{e["title"]}”: no pages listed')
    if problems:
        sys.exit("Fix these entries in data/tools.json:\n  " + "\n  ".join(problems))

    items.sort(key=sort_key)
    for page, (filename, _) in PAGES.items():
        path = ROOT / filename
        chosen = [e for e in items if page in e.get("pages", {})]
        text = path.read_text(encoding="utf-8")
        a, b = text.index(START) + len(START), text.index(END)
        path.write_text(text[:a] + "".join(entry(e, page, e["pages"][page]) for e in chosen) + text[b:],
                        encoding="utf-8")
        print(f"Wrote {len(chosen)} entries to {filename}")


if __name__ == "__main__":
    main()
