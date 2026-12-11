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
| `literature.html` | Academic Literature |
| `events.html` | Events & Announcements |
| `involved.html` | Get Involved |
| `css/style.css` | Shared styles |
| `js/app.js` | Mobile menu and collection filters (an entry can carry several topics, separated by `|` in `data-type`) |
| `data/literature.json` | Academic Literature entries (edit this, then run the build script) |
| `scripts/build_literature.py` | Writes the literature entries into `literature.html` |
| `data/toolkits.json` | Toolkits & Guides entries (edit this, then run the build script) |
| `scripts/build_toolkits.py` | Writes the toolkit entries into `toolkits.html` |
| `data/events.json` | Upcoming events (edit this, then run the build script) |
| `data/announcements.json` | Announcements (edit this, then run the events build script) |
| `scripts/build_events.py` | Writes the events and announcements into `events.html` |
| `images/` | Brand mark and page illustrations |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are |

The site is a working draft. Several sections still hold placeholder entries awaiting review.

## Adding academic literature

Add an entry to `data/literature.json`, then run `python3 scripts/build_literature.py` from the repository root and commit both files. Entries are sorted by year (newest first), then by first author. Topics must match the filter buttons on `literature.html`.

## Adding toolkits and guides

Add an entry to `data/toolkits.json`, then run `python3 scripts/build_toolkits.py` from the repository root and commit both files. The `kind` field must match one of the filter buttons on `toolkits.html`.

## Adding events

Add an event to `data/events.json`, then run `python3 scripts/build_events.py` from the repository root and commit both files. Events are listed soonest first, and each one is hidden automatically once its `end` date has passed.

## Adding announcements

Add an announcement to `data/announcements.json` with `title`, `posted` and `text` (and optionally `url`, `link_text` and `expires`), then run `python3 scripts/build_events.py`. The Announcements section appears only when there is at least one announcement that has not expired.
