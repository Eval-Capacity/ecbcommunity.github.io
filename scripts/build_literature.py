"""Write the entries in data/literature.json into literature.html.

Run from the repository root:  python3 scripts/build_literature.py
The script replaces everything between the literature:start and
literature:end markers in literature.html, so edit the JSON file, not the
generated HTML.
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "literature.json"
PAGE = ROOT / "literature.html"
START, END = "<!-- literature:start -->", "<!-- literature:end -->"

ICON = ('<span class="icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M5 1h10l5 5v17H5ZM15 1v6h5M8 12h9M8 16h9M8 20h6"/></svg></span>')


def authors_apa(names):
    if len(names) == 1:
        return names[0]
    if len(names) <= 20:
        return ", ".join(names[:-1]) + ", & " + names[-1]
    return ", ".join(names[:19]) + ", … " + names[-1]


def editors_apa(names):
    """Editors are given as "K. E. Newcomer" (initials first), APA style."""
    if len(names) == 1:
        return f"{names[0]} (Ed.)"
    if len(names) == 2:
        return f"{names[0]} & {names[1]} (Eds.)"
    return ", ".join(names[:-1]) + f", & {names[-1]} (Eds.)"


def citation(e):
    e = {k: html.escape(str(v)) if isinstance(v, (str, int)) else v for k, v in e.items()}
    if e.get("type") == "Book chapter":
        parts = (f'{html.escape(authors_apa(e["authors"]))} ({e["year"]}). In '
                 f'{html.escape(editors_apa(e["editors"]))}, <em>{e["source"]}</em>')
        if e.get("pages"):
            parts += f' (pp. <span class="nw">{e["pages"]}</span>)'
        return parts + (f'. {e["publisher"]}.' if e.get("publisher") else ".")
    parts = f'{html.escape(authors_apa(e["authors"]))} ({e["year"]}). <em>{e["source"]}</em>'
    if e.get("volume"):
        parts += f', <em>{e["volume"]}</em>'
        if e.get("issue"):
            parts += f'({e["issue"]})'
    if e.get("pages"):
        parts += f', <span class="nw">{e["pages"]}</span>'
    return parts + "."


def entry(e):
    link = f'https://doi.org/{e["doi"]}' if e.get("doi") else e.get("url", "")
    topics = "|".join(e["topics"])
    tags = "".join(f'<span class="tag">{html.escape(t)}</span>' for t in e["topics"])
    summary = f'<p class="summary">{html.escape(e["summary"])}</p>' if e.get("summary") else ""
    meta = " · ".join(x for x in (e.get("type"), e.get("language")) if x)
    button = ""
    if link:
        label = html.escape(f'Read “{e["title"]}” (opens in a new tab)', quote=True)
        button = (f'<a class="button visit" href="{html.escape(link, quote=True)}" target="_blank" '
                  f'rel="noopener" aria-label="{label}">{"Read chapter" if e.get("type") == "Book chapter" else "Read article"} <span aria-hidden="true">↗</span></a>')
    doi_label = html.escape(e.get("doi_label", "DOI"))
    doi = (f'<span class="doi">{doi_label}: <a href="{html.escape(link, quote=True)}" target="_blank" '
           f'rel="noopener">{html.escape(e["doi"])}</a></span>') if e.get("doi") else ""
    return (f'<article class="entry publication" data-type="{html.escape(topics, quote=True)}">{ICON}'
            f'<div><h3>{html.escape(e["title"])}</h3><p class="cite">{citation(e)}</p>{summary}'
            f'<p class="meta">{html.escape(meta)}{" · " if meta and doi else ""}{doi}</p></div>'
            f'<div class="tags">{tags}</div>{button}</article>')


def main():
    items = json.loads(DATA.read_text(encoding="utf-8"))
    items.sort(key=lambda e: (-int(e["year"]), e["authors"][0].lower(), e["title"].lower()))
    block = "".join(entry(e) for e in items)
    page = PAGE.read_text(encoding="utf-8")
    a, b = page.index(START) + len(START), page.index(END)
    PAGE.write_text(page[:a] + block + page[b:], encoding="utf-8")
    print(f"Wrote {len(items)} entries to {PAGE.name}")


if __name__ == "__main__":
    main()
