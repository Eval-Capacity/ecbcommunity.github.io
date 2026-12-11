"""Write the entries in data/events.json into events.html.

Run from the repository root:  python3 scripts/build_events.py
The script replaces everything between the events:start and events:end
markers in events.html, so edit the JSON file, not the generated HTML.
Events are listed soonest first. Visitors' browsers hide an event once its
"end" date has passed, so old events drop off without an edit; remove them
from the JSON file whenever convenient.
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "events.json"
PAGE = ROOT / "events.html"
START, END = "<!-- events:start -->", "<!-- events:end -->"

ICON = ('<span class="icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<rect x="2" y="4" width="20" height="18" rx="2"/><path d="M2 10h20M7 1v5M17 1v5"/></svg></span>')


def entry(e):
    esc = html.escape
    theme = f'<p class="cite">Theme: {esc(e["theme"])}</p>' if e.get("theme") else ""
    label = esc(f'Details for {e["title"]} (opens in a new tab)', quote=True)
    return (f'<article class="entry publication event" data-end="{esc(e["end"], quote=True)}">{ICON}'
            f'<div><h3>{esc(e["title"])}</h3><p class="cite">{esc(e["when"])} · {esc(e["where"])}</p>{theme}'
            f'<p class="meta">Hosted by {esc(e["host"])}</p></div>'
            f'<div class="tags"><span class="tag">{esc(e["kind"])}</span></div>'
            f'<a class="button visit" href="{esc(e["url"], quote=True)}" target="_blank" rel="noopener" '
            f'aria-label="{label}">Event details <span aria-hidden="true">↗</span></a></article>')


def main():
    items = sorted(json.loads(DATA.read_text(encoding="utf-8")), key=lambda e: (e["start"], e["title"]))
    page = PAGE.read_text(encoding="utf-8")
    a, b = page.index(START) + len(START), page.index(END)
    PAGE.write_text(page[:a] + "".join(entry(e) for e in items) + page[b:], encoding="utf-8")
    print(f"Wrote {len(items)} events to {PAGE.name}")


if __name__ == "__main__":
    main()
