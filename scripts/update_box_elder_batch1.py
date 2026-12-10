#!/usr/bin/env python3
from license_tracker import upsert_city

BE_1 = [
    dict(
        city_name="Brigham City", county="Box Elder",
        portal_url="https://bcutah.gov",
        comm_status=2,
        comm_url="https://bcutah.gov",
        comm_fmt="CivicEngage Dir",
        home_status=2,
        home_url="https://bcutah.gov",
        home_fmt="CivicEngage Dir",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="CivicEngage BusinessDirectoryii.aspx alongside /199/Business-Licensing. Verify directory completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="Tremonton", county="Box Elder",
        portal_url="https://tremontoncity.gov",
        comm_status=2,
        comm_url="https://tremontoncity.gov",
        comm_fmt="Web Directory",
        home_status=2,
        home_url="https://tremontoncity.gov",
        home_fmt="Web Directory",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Public Business Directory at /business-directory/ alongside /business-licensing/. Verify completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="Perry", county="Box Elder",
        portal_url="https://perrycity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee schedule page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Willard", county="Box Elder",
        portal_url="https://willardcity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & renewal portal only; no public active or historical business license roster published."
    ),
    dict(
        city_name="Garland", county="Box Elder",
        portal_url="https://garlandutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & ordinance page only; no public commercial, home-based, or historical license list."
    ),
    dict(
        city_name="Honeyville", county="Box Elder",
        portal_url="https://honeyvillecity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee info page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Mantua", county="Box Elder",
        portal_url="https://townofmantua.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town application forms only; no public active or historical business license list published."
    ),
    dict(
        city_name="Corinne", county="Box Elder",
        portal_url="https://corinnecity.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city portal without published business license roster; GRAMA request required."
    ),
]

for item in BE_1:
    upsert_city(**item)
print("Box Elder County Batch 1 (8 cities) logged!")
