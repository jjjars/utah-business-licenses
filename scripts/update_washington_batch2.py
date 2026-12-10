#!/usr/bin/env python3
import sqlite3
from license_tracker import upsert_city, DB_PATH

WASH_2 = [
    dict(
        city_name="Springdale", county="Washington",
        portal_url="https://springdaletown.com",
        comm_status=2,
        comm_url="https://springdaletown.com",
        comm_fmt="CivicEngage Dir",
        home_status=2,
        home_url="https://springdaletown.com",
        home_fmt="CivicEngage Dir",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Live CivicEngage BusinessDirectoryii.aspx alongside /163/Business-Licensing. Missing license dates, owner names & past archives (GRAMA needed)."
    ),
    dict(
        city_name="Hildale", county="Washington",
        portal_url="https://hildalecity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee portal only; no public commercial, home-based, or historical license roster published."
    ),
    dict(
        city_name="Virgin", county="Washington",
        portal_url="https://utah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & ordinance page only; no public active or historical business license list published."
    ),
    dict(
        city_name="Rockville", county="Washington",
        portal_url="https://rockvilleutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town application forms only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Leeds", county="Washington",
        portal_url="https://leedstown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee schedule info only; no public active or historical business license roster published."
    ),
    dict(
        city_name="New Harmony", county="Washington",
        portal_url="https://newharmonyutah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Apple Valley", county="Washington",
        portal_url="https://applevalleyut.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & renewal portal only; no public commercial, home-based, or historical license list published."
    ),
]

for item in WASH_2:
    upsert_city(**item)

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT city_name, checklist_status, current_commercial_format
    FROM utah_municipal_license_sources
    WHERE county = 'Washington'
    ORDER BY checklist_status, city_name
""").fetchall()
conn.close()

print(f"\n=== WASHINGTON COUNTY AUDIT ({len(rows)} MUNICIPALITIES) ===")
for cname, st, fmt in rows:
    print(f"  {cname:20} | {st:15} | Format: {fmt or 'None (GRAMA)'}")
