#!/usr/bin/env python3
from license_tracker import upsert_city

BATCH_A = [
    dict(
        city_name="Springville",
        county="Utah",
        portal_url="https://www.springvilleutah.gov/community-development/business-licensing/business-license-lists/",
        comm_status=2,
        comm_url="https://www.springvilleutah.gov/community-development/business-licensing/business-license-lists/",
        comm_fmt="PDF (Active + Monthly)",
        home_status=2,
        home_url="https://www.springvilleutah.gov/community-development/business-licensing/business-license-lists/",
        home_fmt="PDF (Active + Monthly)",
        past_status=1,
        past_url="https://www.springvilleutah.gov/community-development/business-licensing/business-license-lists/",
        closures_url="",
        status="In Progress",
        notes="Active & archived business license PDFs (Name, Location, License Type, Phone, Owner Name). Verify latest 2026 PDF link on page."
    ),
    dict(
        city_name="Highland",
        county="Utah",
        portal_url="https://www.highlandut.gov/336/Business-Licensing",
        comm_status=2,
        comm_url="https://www.highlandut.gov/979/Businesses-in-Highland-City",
        comm_fmt="Web Page / PDF",
        home_status=2,
        home_url="https://www.highlandut.gov/979/Businesses-in-Highland-City",
        home_fmt="Web Page / PDF",
        past_status=2,
        past_url="https://www.highlandut.gov/DocumentCenter/View/1348",
        closures_url="",
        status="In Progress",
        notes="Businesses-in-Highland-City splits Commercial, Home-Based & STR; DocumentCenter has historical license PDFs. Check for latest 2026 PDF."
    ),
    dict(
        city_name="Santaquin",
        county="Utah",
        portal_url="https://www.santaquin.gov/1501/Local-Businesses-Directory",
        comm_status=2,
        comm_url="https://www.santaquin.gov/1501/Local-Businesses-Directory",
        comm_fmt="HTML List",
        home_status=2,
        home_url="https://www.santaquin.gov/1501/Local-Businesses-Directory",
        home_fmt="HTML List",
        past_status=3,
        past_url="",
        closures_url="",
        status="In Progress",
        notes="Active A-Z Local Businesses Directory (Name & Category only). Missing street addresses, permit #, dates, owners & archives (GRAMA needed)."
    ),
    dict(
        city_name="Lehi",
        county="Utah",
        portal_url="https://www.lehi-ut.gov/business-development/business-licensing/",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Online application/fee portal only (businesslicenses@lehi-ut.gov); no public active or historical license roster published."
    ),
    dict(
        city_name="Saratoga Springs",
        county="Utah",
        portal_url="https://saratogasprings-ut.gov",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="CivicPlus QuickLinks CID=45 is a general resource directory, not a license roster. No public license list; GRAMA needed."
    ),
    dict(
        city_name="Salem",
        county="Utah",
        portal_url="https://salemcity.org",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & renewal portal only; no public commercial, home-based, or historical license roster published."
    ),
]

for item in BATCH_A:
    upsert_city(**item)
print("Utah County Batch 2A (6 cities) logged!")
