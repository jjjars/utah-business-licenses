#!/usr/bin/env python3
from license_tracker import upsert_city

WASH_1 = [
    dict(
        city_name="Hurricane", county="Washington",
        portal_url="https://cityofhurricane.com",
        comm_status=2,
        comm_url="https://revize.com",
        comm_fmt="PDF (Active Master)",
        home_status=2,
        home_url="https://revize.com",
        home_fmt="PDF (Active Master)",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Active Business List PDF on Revize (Name, Address, Phone, Owner Name, Business Type). Missing license dates, Comm/Home split & past archives (GRAMA needed)."
    ),
    dict(
        city_name="Washington", county="Washington",
        portal_url="https://washingtoncity.org",
        comm_status=2,
        comm_url="https://washingtoncity.org",
        comm_fmt="Web Directory",
        home_status=2,
        home_url="https://washingtoncity.org",
        home_fmt="Web Directory",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Public Business Directory at /businesses alongside /licensing portal. Verify directory completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="St. George", county="Washington",
        portal_url="https://sgcityutah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Citizen Self Service online application/renewal portal only (bl@sgcityutah.gov); no public active or past license roster published."
    ),
    dict(
        city_name="Ivins", county="Washington",
        portal_url="https://ivinsutah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee schedule page only; no public commercial, home-based, or historical license list."
    ),
    dict(
        city_name="Santa Clara", county="Washington",
        portal_url="https://santaclarautah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Online application & renewal portal only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="La Verkin", county="Washington",
        portal_url="https://laverkincity.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee guide page only; no public active or historical business license list published."
    ),
    dict(
        city_name="Toquerville", county="Washington",
        portal_url="https://toquerville.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & ordinance portal only; no public commercial, home-based, or historical license roster."
    ),
]

for item in WASH_1:
    upsert_city(**item)
print("Washington County Batch 1 (7 cities) logged!")
