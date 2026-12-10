#!/usr/bin/env python3
import sqlite3
from license_tracker import upsert_city, DB_PATH

CACHE_2 = [
    dict(
        city_name="Millville", county="Cache",
        portal_url="https://millvillecity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & ordinance page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Richmond", county="Cache",
        portal_url="https://richmondutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee schedule info only; no public active or historical business license roster."
    ),
    dict(
        city_name="Lewiston", county="Cache",
        portal_url="https://lewiston-ut.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city application forms only; no public commercial, home-based, or historical license list."
    ),
    dict(
        city_name="River Heights", county="Cache",
        portal_url="https://riverheights.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee info page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Mendon", county="Cache",
        portal_url="https://mendoncity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city application & ordinance info only; no public active or historical business license list."
    ),
    dict(
        city_name="Newton", county="Cache",
        portal_url="https://newtontown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Clarkston", county="Cache",
        portal_url="https://clarkstontown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Cornish", county="Cache",
        portal_url="https://cornishtown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Paradise", county="Cache",
        portal_url="https://paradisetownutah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Trenton", county="Cache",
        portal_url="https://trentontown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Amalga", county="Cache",
        portal_url="https://amalgatown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
]

for item in CACHE_2:
    upsert_city(**item)

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT city_name, checklist_status, current_commercial_format
    FROM utah_municipal_license_sources
    WHERE county = 'Cache'
    ORDER BY checklist_status, city_name
""").fetchall()
conn.close()

print(f"\n=== CACHE COUNTY AUDIT ({len(rows)} MUNICIPALITIES) ===")
for cname, st, fmt in rows:
    print(f"  {cname:20} | {st:15} | Format: {fmt or 'None (GRAMA)'}")
