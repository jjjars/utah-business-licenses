#!/usr/bin/env python3
import sqlite3
from license_tracker import upsert_city, DB_PATH

BE_2 = [
    dict(
        city_name="Elwood", county="Box Elder",
        portal_url="https://elwoodtown.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Town application forms & fee schedule only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Bear River City", county="Box Elder",
        portal_url="https://bearrivercityutah.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city application & ordinance info only; no public active or historical business license roster."
    ),
    dict(
        city_name="Fielding", county="Box Elder",
        portal_url="https://fieldingtown.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Plymouth", county="Box Elder",
        portal_url="https://plymouthutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Portage", county="Box Elder",
        portal_url="https://portagetown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Snowville", county="Box Elder",
        portal_url="https://snowvilletown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Howell", county="Box Elder",
        portal_url="https://howelltown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Deweyville", county="Box Elder",
        portal_url="https://deweyvilleutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="South Willard", county="Box Elder",
        portal_url="https://boxeldercounty.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Unincorporated CDP; business licenses administered by Box Elder County (GRAMA required)."
    ),
    dict(
        city_name="Thatcher", county="Box Elder",
        portal_url="https://boxeldercounty.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Unincorporated CDP; business licenses administered by Box Elder County (GRAMA required)."
    ),
]

for item in BE_2:
    upsert_city(**item)

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT city_name, checklist_status, current_commercial_format
    FROM utah_municipal_license_sources
    WHERE county = 'Box Elder'
    ORDER BY checklist_status, city_name
""").fetchall()
conn.close()

print(f"\n=== BOX ELDER COUNTY AUDIT ({len(rows)} MUNICIPALITIES) ===")
for cname, st, fmt in rows:
    print(f"  {cname:20} | {st:15} | Format: {fmt or 'None (GRAMA)'}")
