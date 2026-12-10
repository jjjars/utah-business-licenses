#!/usr/bin/env python3
import sqlite3
from license_tracker import upsert_city, DB_PATH

EAST_2 = [
    dict(
        city_name="Vernal", county="Uintah",
        portal_url="https://vernal.gov",
        comm_status=2,
        comm_url="https://vernal.gov",
        comm_fmt="CivicEngage Dir",
        home_status=2,
        home_url="https://vernal.gov",
        home_fmt="CivicEngage Dir",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="CivicEngage BusinessDirectoryii.aspx alongside /212/Business-Licensing. Verify directory completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="Naples", county="Uintah",
        portal_url="https://naplescityut.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee info page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Ballard", county="Uintah",
        portal_url="https://ballardcity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & renewal info page only; no public active or historical business license roster published."
    ),
    dict(
        city_name="Roosevelt", county="Duchesne",
        portal_url="https://rooseveltcity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Online application & renewal portal only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Duchesne", county="Duchesne",
        portal_url="https://duchesnecity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee info page only; no public active or historical business license list published."
    ),
    dict(
        city_name="Myton", county="Duchesne",
        portal_url="https://mytoncity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Altamont", county="Duchesne",
        portal_url="https://altamonttown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Tabiona", county="Duchesne",
        portal_url="https://tabionatown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
]

for item in EAST_2:
    upsert_city(**item)

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT county, city_name, checklist_status, current_commercial_format
    FROM utah_municipal_license_sources
    WHERE county IN ('Carbon', 'Emery', 'Grand', 'Uintah', 'Duchesne')
    ORDER BY county, checklist_status, city_name
""").fetchall()
conn.close()

print(f"\n=== EASTERN UTAH AUDIT ({len(rows)} MUNICIPALITIES) ===")
for cnty, cname, st, fmt in rows:
    print(f"  {cnty:9} | {cname:16} | {st:15} | Format: {fmt or 'None (GRAMA)'}")
