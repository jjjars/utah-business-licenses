#!/usr/bin/env python3
import sqlite3
from license_tracker import upsert_city, DB_PATH

SANPETE = [
    dict(
        city_name="Ephraim", county="Sanpete",
        portal_url="https://ephraimcity.org",
        comm_status=2,
        comm_url="https://ephraimcity.org",
        comm_fmt="CivicEngage Dir",
        home_status=2,
        home_url="https://ephraimcity.org",
        home_fmt="CivicEngage Dir",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="CivicEngage BusinessDirectoryii.aspx alongside /160/Business-Licensing. Verify directory completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="Manti", county="Sanpete",
        portal_url="https://manticity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee info page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Mount Pleasant", county="Sanpete",
        portal_url="https://mtpleasantcity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & renewal portal only; no public active or historical business license roster published."
    ),
    dict(
        city_name="Gunnison", county="Sanpete",
        portal_url="https://gunnisoncity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & ordinance page only; no public commercial, home-based, or historical license list."
    ),
    dict(
        city_name="Fairview", county="Sanpete",
        portal_url="https://fairviewcity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee info page only; no public active or historical business license roster published."
    ),
    dict(
        city_name="Moroni", county="Sanpete",
        portal_url="https://moronicity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Centerfield", county="Sanpete",
        portal_url="https://centerfieldcity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Fountain Green", county="Sanpete",
        portal_url="https://fountaingreencity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Spring City", county="Sanpete",
        portal_url="https://springcityutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Mayfield", county="Sanpete",
        portal_url="https://mayfieldtown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Sterling", county="Sanpete",
        portal_url="https://sterlingtown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Wales", county="Sanpete",
        portal_url="https://walestown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Fayette", county="Sanpete",
        portal_url="https://fayettetown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
]

for item in SANPETE:
    upsert_city(**item)

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT county, city_name, checklist_status, current_commercial_format
    FROM utah_municipal_license_sources
    WHERE county IN ('Iron', 'Sanpete')
    ORDER BY county, checklist_status, city_name
""").fetchall()
conn.close()

print(f"\n=== IRON & SANPETE AUDIT ({len(rows)} MUNICIPALITIES) ===")
for cnty, cname, st, fmt in rows:
    print(f"  {cnty:8} | {cname:18} | {st:15} | Format: {fmt or 'None (GRAMA)'}")
