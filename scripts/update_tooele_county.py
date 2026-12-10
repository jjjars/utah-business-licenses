#!/usr/bin/env python3
import sqlite3
from license_tracker import upsert_city, DB_PATH

TOOELE = [
    dict(
        city_name="Tooele", county="Tooele",
        portal_url="https://tooelecity.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Online application & renewal portal only; no public commercial, home-based, or historical license roster published."
    ),
    dict(
        city_name="Grantsville", county="Tooele",
        portal_url="https://grantsvilleut.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee schedule portal only; no public active or historical business license roster published."
    ),
    dict(
        city_name="Erda", county="Tooele",
        portal_url="https://erda.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="City licensing application portal only; no public commercial, home-based, or historical license list."
    ),
    dict(
        city_name="Stansbury Park", county="Tooele",
        portal_url="https://tooeleco.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Unincorporated CDP; business licenses administered by Tooele County Community Development (GRAMA required)."
    ),
    dict(
        city_name="Stockton", county="Tooele",
        portal_url="https://stocktontown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town application forms only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Vernon", county="Tooele",
        portal_url="https://townofvernon.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Rush Valley", county="Tooele",
        portal_url="https://rushvalleytown.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Wendover", county="Tooele",
        portal_url="https://wendoverut.us",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee portal only; no public commercial, home-based, or historical license roster published."
    ),
]

for item in TOOELE:
    upsert_city(**item)

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT county, city_name, checklist_status, current_commercial_format
    FROM utah_municipal_license_sources
    WHERE county IN ('Wasatch', 'Tooele')
    ORDER BY county, checklist_status, city_name
""").fetchall()
conn.close()

print(f"\n=== WASATCH & TOOELE AUDIT ({len(rows)} MUNICIPALITIES) ===")
for cnty, cname, st, fmt in rows:
    print(f"  {cnty:8} | {cname:20} | {st:15} | Format: {fmt or 'None (GRAMA)'}")
