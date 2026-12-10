#!/usr/bin/env python3
import sqlite3
from license_tracker import upsert_city, DB_PATH

MILLARD = [
    dict(
        city_name="Fillmore", county="Millard",
        portal_url="https://fillmorecity.org",
        comm_status=2,
        comm_url="https://fillmorecity.org",
        comm_fmt="Web Directory",
        home_status=2,
        home_url="https://fillmorecity.org",
        home_fmt="Web Directory",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Public Business Directory at /businesses alongside /business-licenses. Verify completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="Delta", county="Millard",
        portal_url="https://utah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee schedule page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Hinckley", county="Millard",
        portal_url="https://hinckleytown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Holden", county="Millard",
        portal_url="https://holdentown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Kanosh", county="Millard",
        portal_url="https://kanoshtown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Leamington", county="Millard",
        portal_url="https://leamingtontown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Lynndyl", county="Millard",
        portal_url="https://lynndyltown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Meadow", county="Millard",
        portal_url="https://meadowtown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Oak City", county="Millard",
        portal_url="https://oakcityutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Scipio", county="Millard",
        portal_url="https://scipiotown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
]

for item in MILLARD:
    upsert_city(**item)

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT county, city_name, checklist_status, current_commercial_format
    FROM utah_municipal_license_sources
    WHERE county IN ('Sevier', 'Millard')
    ORDER BY county, checklist_status, city_name
""").fetchall()
conn.close()

print(f"\n=== SEVIER & MILLARD AUDIT ({len(rows)} MUNICIPALITIES) ===")
for cnty, cname, st, fmt in rows:
    print(f"  {cnty:8} | {cname:18} | {st:15} | Format: {fmt or 'None (GRAMA)'}")
