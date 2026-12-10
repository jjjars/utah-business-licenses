#!/usr/bin/env python3
import sqlite3
from license_tracker import upsert_city, DB_PATH

FINAL_4 = [
    dict(
        city_name="Cottonwood Heights",
        county="Salt Lake",
        portal_url="https://www.cottonwoodheights.utah.gov/doing-business/business-licensing",
        comm_status=2,
        comm_url="https://www.cottonwoodheights.utah.gov/community/advanced-components/list-detail-pages/business-directory-list",
        comm_fmt="HTML List",
        home_status=2,
        home_url="https://www.cottonwoodheights.utah.gov/community/advanced-components/list-detail-pages/business-directory-list",
        home_fmt="HTML List",
        past_status=2,
        past_url="https://www.cottonwoodheights.utah.gov/doing-business/business-licensing/new-business-list",
        closures_url="",
        status="In Progress",
        notes="Active combined HTML business directory (Name, Address, Phone) + New Business List subpage. Missing license dates, owner names, and closures (GRAMA needed)."
    ),
    dict(
        city_name="Murray",
        county="Salt Lake",
        portal_url="https://www.murray.utah.gov/361/Business-Licensing",
        comm_status=3,
        comm_url="",
        comm_fmt="",
        home_status=3,
        home_url="",
        home_fmt="",
        past_status=3,
        past_url="",
        closures_url="",
        status="GRAMA Required",
        notes="Citizen Self Service (E360) application/renewal portal only; no public active or past license roster published online."
    ),
    dict(
        city_name="Alta",
        county="Salt Lake",
        portal_url="https://townofalta.utah.gov/business-licensing/",
        comm_status=3,
        comm_url="",
        comm_fmt="",
        home_status=3,
        home_url="",
        home_fmt="",
        past_status=3,
        past_url="",
        closures_url="",
        status="GRAMA Required",
        notes="Online application portal only; no public commercial, home-based, or historical license list published."
    ),
    dict(
        city_name="Brighton",
        county="Salt Lake",
        portal_url="https://www.brighton.utah.gov/170/Licenses-and-Permits",
        comm_status=3,
        comm_url="",
        comm_fmt="",
        home_status=3,
        home_url="",
        home_fmt="",
        past_status=3,
        past_url="",
        closures_url="",
        status="GRAMA Required",
        notes="Administered by Greater Salt Lake Municipal Services District (MSD). No public business roster on Brighton site; GRAMA goes to MSD."
    ),
]

for item in FINAL_4:
    upsert_city(**item)

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT city_name, checklist_status, current_commercial_format, has_past_licenses
    FROM utah_municipal_license_sources
    WHERE county = 'Salt Lake'
    ORDER BY checklist_status, city_name
""").fetchall()
conn.close()

print(f"\n=== SALT LAKE COUNTY AUDIT ({len(rows)}/18 CITIES) ===")
for cname, st, fmt, past in rows:
    print(f"  {cname:20} | {st:15} | Format: {fmt or 'None (GRAMA)':22} | PastFlag: {past}")
