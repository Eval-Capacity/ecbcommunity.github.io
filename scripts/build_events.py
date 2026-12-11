"""Write the entries in data/events.json into events.html.

Run from the repository root:  python3 scripts/build_events.py
The script replaces everything between the events:start and events:end
markers in events.html, so edit the JSON file, not the generated HTML.
Events are listed soonest first. Visitors' browsers hide an event once its
"end" date has passed, so old events drop off without an edit; remove them
from the JSON file whenever convenient.

It also writes data/announcements.json into the Announcements section
(between the announcements:start and announcements:end markers). Each
announcement needs "title", "posted" (YYYY-MM-DD) and "text"; "url",
"link_text" and "expires" (YYYY-MM-DD) are optional. Announcements are listed
newest first, and the section is left out entirely while the file is empty.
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


MEGAPHONE = ('<span class="icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
             'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
             '<path d="M3 10v4h4l7 5V5L7 10H3ZM18 8a5 5 0 0 1 0 8M21 5a9 9 0 0 1 0 14"/></svg></span>')


def announcement(a):
    esc = html.escape
    expires = f' data-end="{esc(a["expires"], quote=True)}"' if a.get("expires") else ""
    button = ""
    if a.get("url"):
        label = esc(f'{a.get("link_text", "Learn more")}: {a["title"]} (opens in a new tab)', quote=True)
        button = (f'<a class="button visit" href="{esc(a["url"], quote=True)}" target="_blank" rel="noopener" '
                  f'aria-label="{label}">{esc(a.get("link_text", "Learn more"))} <span aria-hidden="true">↗</span></a>')
    return (f'<article class="entry publication announcement"{expires}>{MEGAPHONE}'
            f'<div><h3>{esc(a["title"])}</h3><p class="cite">{esc(a["text"])}</p>'
            f'<p class="meta">Posted {esc(a["posted"])}</p></div><div class="tags"></div>{button}</article>')


def write_announcements(page):
    path = ROOT / "data" / "announcements.json"
    items = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    items.sort(key=lambda a: a["posted"], reverse=True)
    block = ""
    if items:
        block = ('<section class="prose" id="announcements"><h2>Announcements</h2><div class="entries">'
                 + "".join(announcement(a) for a in items) + '</div></section>')
    s, e = "<!-- announcements:start -->", "<!-- announcements:end -->"
    a, b = page.index(s) + len(s), page.index(e)
    print(f"Wrote {len(items)} announcements")
    return page[:a] + block + page[b:]


def main():
    items = sorted(json.loads(DATA.read_text(encoding="utf-8")), key=lambda e: (e["start"], e["title"]))
    page = PAGE.read_text(encoding="utf-8")
    a, b = page.index(START) + len(START), page.index(END)
    page = page[:a] + "".join(entry(e) for e in items) + page[b:]
    PAGE.write_text(write_announcements(page), encoding="utf-8")
    print(f"Wrote {len(items)} events to {PAGE.name}")


if __name__ == "__main__":
    main()
