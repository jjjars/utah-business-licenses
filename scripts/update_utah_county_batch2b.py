#!/usr/bin/env python3
import sqlite3
from license_tracker import upsert_city, DB_PATH

BATCH_B = [
    dict(
        city_name="Cedar Hills",
        county="Utah",
        portal_url="https://www.cedarhills.org/page/business-licensing/",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee portal only; no public commercial, home-based, or historical license list published."
    ),
    dict(
        city_name="Cedar Fort",
        county="Utah",
        portal_url="https://townofcedarfort.com",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Elk Ridge",
        county="Utah",
        portal_url="https://elkridgecity.org",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="City portal without published active or past business license roster; GRAMA request required."
    ),
    dict(
        city_name="Fairfield",
        county="Utah",
        portal_url="https://www.fairfieldtown.org/grama-request",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="No public business license list; town directs records inquiries to online GRAMA request page."
    ),
    dict(
        city_name="Genola",
        county="Utah",
        portal_url="https://genola.org/",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal with application forms only; no public business license roster published."
    ),
    dict(
        city_name="Goshen",
        county="Utah",
        portal_url="https://goshenutah.org",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Woodland Hills",
        county="Utah",
        portal_url="https://woodlandhills-ut.gov",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="City portal without published business license roster; GRAMA request required."
    ),
]

for item in BATCH_B:
    upsert_city(**item)

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT city_name, checklist_status, current_commercial_format
    FROM utah_municipal_license_sources
    WHERE county = 'Utah'
    ORDER BY checklist_status, city_name
""").fetchall()
conn.close()

print(f"\n=== UTAH COUNTY AUDIT ({len(rows)} MUNICIPALITIES) ===")
for cname, st, fmt in rows:
    print(f"  {cname:20} | {st:15} | Format: {fmt or 'None (GRAMA)'}")
