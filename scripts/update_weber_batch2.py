#!/usr/bin/env python3
import sqlite3
from license_tracker import upsert_city, DB_PATH

WEBER_2 = [
    dict(
        city_name="Marriott-Slaterville", county="Weber",
        portal_url="https://marriott-slaterville.org",
        comm_status=2,
        comm_url="https://revize.com",
        comm_fmt="PDF (Active Master)",
        home_status=2,
        home_url="https://revize.com",
        home_fmt="PDF (Active Master)",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Active master PDF (Business Name, Street Address, Phone, Category). Missing license dates, owner names & past archives (GRAMA needed)."
    ),
    dict(
        city_name="Plain City", county="Weber",
        portal_url="https://plaincityutah.org",
        comm_status=2,
        comm_url="https://plaincityutah.org",
        comm_fmt="Web Directory",
        home_status=2,
        home_url="https://plaincityutah.org",
        home_fmt="Web Directory",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Public Business Directory page alongside Business Licensing portal. Verify directory completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="Washington Terrace", county="Weber",
        portal_url="https://washingtonterracecity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & licensing guide only; no public commercial, home-based, or historical license list."
    ),
    dict(
        city_name="Harrisville", county="Weber",
        portal_url="https://cityofharrisville.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Online application/renewal portal only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Hooper", county="Weber",
        portal_url="https://hoopercity.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee info only; no public active or historical business license roster published."
    ),
    dict(
        city_name="Uintah", county="Weber",
        portal_url="https://uintahcity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town application forms only; no public commercial, home-based, or historical license list."
    ),
    dict(
        city_name="Huntsville", county="Weber",
        portal_url="https://huntsvilleutah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town application & ordinance info only; no public business license roster published."
    ),
]

for item in WEBER_2:
    upsert_city(**item)

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT city_name, checklist_status, current_commercial_format
    FROM utah_municipal_license_sources
    WHERE county = 'Weber'
    ORDER BY checklist_status, city_name
""").fetchall()
conn.close()

print(f"\n=== WEBER COUNTY AUDIT ({len(rows)} MUNICIPALITIES) ===")
for cname, st, fmt in rows:
    print(f"  {cname:22} | {st:15} | Format: {fmt or 'None (GRAMA)'}")
