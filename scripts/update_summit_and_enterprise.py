#!/usr/bin/env python3
import sqlite3
from license_tracker import upsert_city, DB_PATH

BATCH = [
    dict(
        city_name="Enterprise", county="Washington",
        portal_url="https://enterpriseutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee info portal only; no public commercial, home-based, or historical license roster published."
    ),
    dict(
        city_name="Park City", county="Summit",
        portal_url="https://parkcity.org",
        comm_status=2,
        comm_url="https://parkcity.org",
        comm_fmt="CSV/XLSX + Monthly PDF",
        home_status=2,
        home_url="https://parkcity.org",
        home_fmt="CSV/XLSX + Monthly PDF",
        past_status=2,
        past_url="https://parkcity.org",
        closures_url="",
        status="In Progress",
        notes="Active Business License List (CSV/XLSX) + monthly new license lists on portal (covers Commercial, Home-Based, Nightly Rental). Grab direct file URL on page."
    ),
    dict(
        city_name="Coalville", county="Summit",
        portal_url="https://coalvillecity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee schedule page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Kamas", county="Summit",
        portal_url="https://kamascityut.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & renewal portal only; no public active or historical business license list published."
    ),
    dict(
        city_name="Oakley", county="Summit",
        portal_url="https://oakleycity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town application & ordinance portal only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Francis", county="Summit",
        portal_url="https://francisutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee info only; no public active or historical business license list published."
    ),
    dict(
        city_name="Henefer", county="Summit",
        portal_url="https://heneferutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
]

for item in BATCH:
    upsert_city(**item)

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT county, city_name, checklist_status, current_commercial_format
    FROM utah_municipal_license_sources
    WHERE county IN ('Washington', 'Summit')
    ORDER BY county, checklist_status, city_name
""").fetchall()
conn.close()

print(f"\n=== WASHINGTON (15) & SUMMIT (6) AUDIT ({len(rows)} TOTAL) ===")
for cnty, cname, st, fmt in rows:
    print(f"  {cnty:11} | {cname:20} | {st:15} | Format: {fmt or 'None (GRAMA)'}")
