#!/usr/bin/env python3
import sqlite3
from license_tracker import upsert_city, DB_PATH

BATCH_2 = [
    dict(
        city_name="Centerville", county="Davis",
        portal_url="https://centervilleutah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Electronic application/renewal portal only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="North Salt Lake", county="Davis",
        portal_url="https://nslcity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Online application/renewal portal only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Woods Cross", county="Davis",
        portal_url="https://woodscross.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="CityInspect application/renewal portal only; no public active or past license list published."
    ),
    dict(
        city_name="Clinton", county="Davis",
        portal_url="https://utah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application PDFs & forms portal only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="West Point", county="Davis",
        portal_url="https://westpointutah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Civic Review online application portal only; no public active or historical license roster."
    ),
    dict(
        city_name="Fruit Heights", county="Davis",
        portal_url="https://www.fruitheights.gov/206/Business-Licensing",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & ordinance info only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="West Bountiful", county="Davis",
        portal_url="https://wbcityut.gov/business-license/",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="PDF application & renewal portal only (Licensing@wbcityut.gov); no public active or past license list."
    ),
]

for item in BATCH_2:
    upsert_city(**item)

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT city_name, checklist_status, current_commercial_format
    FROM utah_municipal_license_sources
    WHERE county = 'Davis'
    ORDER BY checklist_status, city_name
""").fetchall()
conn.close()

print(f"\n=== DAVIS COUNTY AUDIT ({len(rows)} MUNICIPALITIES) ===")
for cname, st, fmt in rows:
    print(f"  {cname:20} | {st:15} | Format: {fmt or 'None (GRAMA)'}")
