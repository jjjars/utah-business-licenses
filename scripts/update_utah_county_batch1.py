#!/usr/bin/env python3
from license_tracker import upsert_city

BATCH = [
    dict(
        city_name="Pleasant Grove",
        county="Utah",
        portal_url="https://cms2.revize.com/revize/pleasantgroveut/Documents/Departments/Community%20Development/Business%20Licensing/2025/2025-06-30%20PG%20Business%20Licenses.pdf",
        comm_status=2,
        comm_url="https://cms2.revize.com/revize/pleasantgroveut/Documents/Departments/Community%20Development/Business%20Licensing/2025/2025-06-30%20PG%20Business%20Licenses.pdf",
        comm_fmt="PDF (Active Master)",
        home_status=2,
        home_url="https://cms2.revize.com/revize/pleasantgroveut/Documents/Departments/Community%20Development/Business%20Licensing/2025/2025-06-30%20PG%20Business%20Licenses.pdf",
        home_fmt="PDF (Active Master)",
        past_status=3,
        past_url="",
        closures_url="",
        status="In Progress",
        notes="Gold-standard active PDF (Acct #, Name, Phone, Location, Mail Addr, Owner, Activity, Date, COMM vs HOME OCCP). Check Revize folder for 2026 PDF & past years."
    ),
    dict(
        city_name="Orem",
        county="Utah",
        portal_url="https://orem.gov/businesslicensing/",
        comm_status=2,
        comm_url="https://secure.orem.org/BLSearchSite/",
        comm_fmt="Web Search Portal",
        home_status=2,
        home_url="https://secure.orem.org/BLSearchSite/",
        home_fmt="Web Search Portal",
        past_status=2,
        past_url="https://secure.orem.org/BLSearchSite/",
        closures_url="",
        status="In Progress",
        notes="Interactive BLSearchSite covers 4,000+ Commercial, Home Occupation & Nonprofit licenses (1948-present). Needs scraper or GRAMA for bulk CSV/XLSX."
    ),
    dict(
        city_name="Vineyard",
        county="Utah",
        portal_url="https://www.arcgis.com/apps/dashboards/b52402a1832a49cfa431c9810b2f8b65",
        comm_status=2,
        comm_url="https://www.arcgis.com/apps/dashboards/b52402a1832a49cfa431c9810b2f8b65",
        comm_fmt="ArcGIS Dashboard",
        home_status=2,
        home_url="https://www.arcgis.com/apps/dashboards/b52402a1832a49cfa431c9810b2f8b65",
        home_fmt="ArcGIS Dashboard",
        past_status=3,
        past_url="",
        closures_url="",
        status="In Progress",
        notes="Public ArcGIS Dashboard shows Business Name, Issue Date, License Type & Street Address. Can query underlying ArcGIS REST layer for clean JSON/CSV."
    ),
    dict(
        city_name="Provo",
        county="Utah",
        portal_url="https://www.provo.gov/DocumentCenter/View/7013/2025-10-New-Licenses-PDF",
        comm_status=2,
        comm_url="https://www.provo.gov/DocumentCenter/View/7013/2025-10-New-Licenses-PDF",
        comm_fmt="PDF (Monthly New)",
        home_status=2,
        home_url="https://www.provo.gov/DocumentCenter/View/7013/2025-10-New-Licenses-PDF",
        home_fmt="PDF (Monthly New)",
        past_status=2,
        past_url="https://www.provo.gov/DocumentCenter/View/7013/2025-10-New-Licenses-PDF",
        closures_url="",
        status="In Progress",
        notes="Monthly New Licenses PDFs in DocumentCenter (Name, Total Employees, Street Address). Need main landing page URL for all months & full active roster."
    ),
    dict(
        city_name="Eagle Mountain",
        county="Utah",
        portal_url="https://eaglemountain.gov/eagle-mountain-economic-development/business-licensing/",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee schedule portal only; no public commercial, home-based, or historical license list published."
    ),
    dict(
        city_name="American Fork",
        county="Utah",
        portal_url="https://www.americanfork.gov/724/Business-License",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & forms portal only; no public commercial, home-based, or historical license list published."
    ),
    dict(
        city_name="Spanish Fork",
        county="Utah",
        portal_url="https://www.spanishfork.gov/business-development/business-licenses/",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & licensing guide portal only; no public commercial, home-based, or historical license list published."
    ),
    dict(
        city_name="Payson",
        county="Utah",
        portal_url="https://www.paysonutah.gov/333/Business-Licenses",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & licensing info page only; no public commercial, home-based, or historical license list published."
    ),
    dict(
        city_name="Lindon",
        county="Utah",
        portal_url="https://lindon.gov/250/Business-Licensing",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee forms portal only; no public commercial, home-based, or historical license list published."
    ),
    dict(
        city_name="Alpine",
        county="Utah",
        portal_url="https://www.alpineut.gov/159/Business-Licenses",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & ordinance page only; no public commercial, home-based, or historical license list published."
    ),
    dict(
        city_name="Mapleton",
        county="Utah",
        portal_url="https://mapleton.org/permits-and-forms/image.php",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Permits & license application forms page only; no public active or historical license roster published."
    ),
]

for item in BATCH:
    upsert_city(**item)
print("Utah County Batch 1 (11 cities) updated successfully!")
