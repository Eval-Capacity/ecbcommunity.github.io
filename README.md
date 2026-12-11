# ECB Community of Interest website

Source files for the evaluation capacity building community of interest website, published with GitHub Pages at https://ecbcommunity.github.io.

The site is plain HTML, CSS and JavaScript, with no build step. Changes committed to the `main` branch are published automatically.

## Structure

| File | Page or purpose |
| --- | --- |
| `index.html` | Home |
| `about.html` | About Us |
| `resources.html` | Resources & Networks |
| `networks.html` | Networks & Centres directory |
| `toolkits.html` | Toolkits & Guides |
| `frameworks.html` | Frameworks & Checklists |
| `assessment.html` | Capacity Assessment Tools |
| `literature.html` | Academic Literature |
| `reports.html` | Reports |
| `events.html` | Events & Announcements |
| `involved.html` | Get Involved |
| `css/style.css` | Shared styles |
| `js/app.js` | Mobile menu and collection filters (an entry can carry several topics, separated by `|` in `data-type`) |
| `data/literature.json` | Academic Literature entries (edit this, then run the build script) |
| `scripts/build_literature.py` | Writes the literature entries into `literature.html` |
| `data/tools.json` | Entries for Toolkits & Guides, Frameworks & Checklists and Capacity Assessment Tools (edit this, then run the build script) |
| `scripts/build_tools.py` | Writes those entries into `toolkits.html`, `frameworks.html` and `assessment.html` |
| `data/events.json` | Upcoming events (edit this, then run the build script) |
| `data/announcements.json` | Announcements (edit this, then run the events build script) |
| `scripts/build_events.py` | Writes the events and announcements into `events.html` |
| `images/` | Brand mark and page illustrations |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are |

The site is a working draft. Several sections still hold placeholder entries awaiting review.

## Adding academic literature

Add an entry to `data/literature.json`, then run `python3 scripts/build_literature.py` from the repository root and commit both files. Entries are sorted by year (newest first), then by first author. Topics must match the filter buttons on `literature.html`.

## Adding toolkits, frameworks and assessment tools

All three practical tools pages share one file, `data/tools.json`. Each entry has a `pages` field that says which page or pages it appears on and its filter categories on each, for example `"pages": {"frameworks": ["Checklists"], "assessment": ["Organizational"]}`.

| Page key | Page | Filter categories |
| --- | --- | --- |
| `toolkits` | Toolkits & Guides | Toolkits, Guides, Templates, Resource Collections |
| `frameworks` | Frameworks & Checklists | Frameworks, Models, Checklists |
| `assessment` | Capacity Assessment Tools | Individual, Organizational, System |

Optional fields `instrument`, `type`, `language`, `format` and `access` fill the grey line under each citation. Run `python3 scripts/build_tools.py` from the repository root and commit the JSON file and the pages. The script stops and lists any entry whose page or category does not match.

## Adding events

Add an event to `data/events.json`, then run `python3 scripts/build_events.py` from the repository root and commit both files. Events are listed soonest first, and each one is hidden automatically once its `end` date has passed.

## Adding announcements

Add an announcement to `data/announcements.json` with `title`, `posted` and `text` (and optionally `url`, `link_text` and `expires`), then run `python3 scripts/build_events.py`. The Announcements section appears only when there is at least one announcement that has not expired.

## Adding reports

Add a report to `data/reports.json`, then run `python3 scripts/build_reports.py` from the repository root and commit both files. Topics must match the filter buttons on `reports.html`.
