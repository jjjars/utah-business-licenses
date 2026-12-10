# Utah Business Licenses

City-by-city audit of public business license sources across 262 Utah municipalities,
plus local tracking scripts and GRAMA target lists.

## What's actually here
- `exports/CHECKLIST.md` — 262-city status table (commercial, home-based, closures, portal quirks)
- `exports/GRAMA_ACTION_LIST.md` & `exports/grama_targets.csv` — cities missing public rosters or dates
- `DATA_SOURCES.md` — supplemental parcel dataset notes (kept local, not committed)
- `schema/utah_city_links.sql` — SQLite schema for the tracker DB
- `scripts/` — batch updaters, link checker (`verify_links.py`), export helper, and local UI (`web_gui.py`)

## Why city-by-city
Entity registration lives at the state level; business licensing is split across cities.
Public directories often omit home-based flags, issue dates, and closures.

## How to help (no code needed)
Open an issue with a city name and:
1. A working public roster/directory URL (if one already exists)
2. What fields it actually shows (address, license type, dates, closures)
3. Any GRAMA response format (CSV/XLSX vs. PDF) or fee quote
