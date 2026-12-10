#!/usr/bin/env python3
from license_tracker import upsert_city

BATCH = [
    dict(
        city_name="Lake Point", county="Tooele",
        portal_url="https://lakepoint.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="City business licensing application/fee page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Ophir", county="Tooele",
        portal_url="https://ophirutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Interlaken", county="Wasatch",
        portal_url="https://town-of-interlaken.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small mountain town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Logan", county="Cache",
        portal_url="https://loganutah.gov",
        comm_status=2,
        comm_url="https://loganutah.gov",
        comm_fmt="CivicEngage Dir",
        home_status=2,
        home_url="https://loganutah.gov",
        home_fmt="CivicEngage Dir",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="CivicEngage BusinessDirectoryii.aspx alongside Finance Business Licensing portal. Verify directory completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="North Logan", county="Cache",
        portal_url="https://northlogancity.org",
        comm_status=2,
        comm_url="https://northlogancity.org",
        comm_fmt="Web Directory",
        home_status=2,
        home_url="https://northlogancity.org",
        home_fmt="Web Directory",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Public Business Directory at /business-directory/ alongside /business-licensing/. Verify completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="Providence", county="Cache",
        portal_url="https://providencecity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & renewal portal only; no public commercial, home-based, or historical license roster published."
    ),
    dict(
        city_name="Smithfield", county="Cache",
        portal_url="https://smithfieldcity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee schedule page only; no public active or historical business license roster published."
    ),
    dict(
        city_name="Hyrum", county="Cache",
        portal_url="https://hyrumcity.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee info page only; no public commercial, home-based, or historical license list."
    ),
    dict(
        city_name="Nibley", county="Cache",
        portal_url="https://nibleycity.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Online application & renewal portal only; no public active or historical business license roster published."
    ),
    dict(
        city_name="Wellsville", county="Cache",
        portal_url="https://wellsvillecity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & ordinance page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Hyde Park", county="Cache",
        portal_url="https://utah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee info page only; no public commercial, home-based, or historical license list published."
    ),
]

for item in BATCH:
    upsert_city(**item)
print("Tooele/Wasatch closed out (18/18) + Cache County Batch 1 (8 cities) logged!")
