#!/usr/bin/env python3
from license_tracker import upsert_city

UPDATES = [
    dict(
        city_name="Draper",
        county="Salt Lake",
        portal_url="https://www.draperutah.gov/business-development/business-licenses/",
        comm_status=2,
        comm_url="https://www.draperutah.gov/business-development/business-licenses/",
        comm_fmt="XLSX (Monthly)",
        home_status=2,
        home_url="https://www.draperutah.gov/business-development/business-licenses/",
        home_fmt="XLSX (Monthly)",
        past_status=3,
        past_url="",
        closures_url="",
        status="In Progress",
        notes="Monthly XLSX on portal (e.g. all-active-licenses-updated-11182026.xlsx) covers Commercial & Home Occupation. Need direct static/latest XLSX link & past archives (Wayback/GRAMA)."
    ),
    dict(
        city_name="Bluffdale",
        county="Salt Lake",
        portal_url="https://bluffdale.gov",
        comm_status=2,
        comm_url="https://bluffdale.gov/BusinessDirectoryii.aspx",
        comm_fmt="CivicEngage Dir",
        home_status=2,
        home_url="https://bluffdale.gov/BusinessDirectoryii.aspx",
        home_fmt="CivicEngage Dir",
        past_status=2,
        past_url="https://bluffdale.gov",
        closures_url="",
        status="In Progress",
        notes="Live CivicEngage BusinessDirectoryii.aspx has 677 active listings (Commercial + Home Major/Minor, Name, Owner, Address, Phone). Also has Sept 2021 XLSX & June 2021 PDF archives."
    ),
    dict(
        city_name="South Jordan",
        county="Salt Lake",
        portal_url="https://utah.gov",
        comm_status=2,
        comm_url="https://southjordanutah.gov",
        comm_fmt="CityView / CivicEngage",
        home_status=2,
        home_url="https://southjordanutah.gov",
        home_fmt="CityView / CivicEngage",
        past_status=1,
        past_url="https://www.sjc.utah.gov/Archive.aspx?AMID=46",
        closures_url="",
        status="In Progress",
        notes="Active licenses on CityView Locator + BusinessDirectoryii.aspx. Monthly New Business License PDFs verified at Archive.aspx?AMID=46. Missing bulk active CSV/XLSX & closures."
    ),
    dict(
        city_name="Herriman",
        county="Salt Lake",
        portal_url="https://www.herriman.gov/business-directory",
        comm_status=1,
        comm_url="https://www.herriman.gov/business-directory#commercial",
        comm_fmt="HTML Table",
        home_status=1,
        home_url="https://www.herriman.gov/business-directory#homeoccup",
        home_fmt="HTML Table",
        past_status=3,
        past_url="",
        closures_url="",
        status="In Progress",
        notes="HTML tables on /business-directory have both Commercial & Home Occupation lists (Name, Type, Phone only). Missing addresses, permit #, dates, owners, and past archives (GRAMA needed)."
    ),
    dict(
        city_name="Midvale",
        county="Salt Lake",
        portal_url="https://www.midvale.utah.gov/government/departments/community_development/business_licensing/index.php",
        comm_status=0,
        comm_url="",
        comm_fmt="",
        home_status=0,
        home_url="",
        home_fmt="",
        past_status=0,
        past_url="",
        closures_url="",
        status="In Progress",
        notes="Revize Business Licensing page found (15 PDF links detected by scout). Need to inspect page manually to separate license roster PDFs from application forms."
    ),
]

for item in UPDATES:
    upsert_city(**item)
print("Scout findings imported and CHECKLIST.md updated!")
