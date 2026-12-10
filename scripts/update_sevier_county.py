#!/usr/bin/env python3
from license_tracker import upsert_city

SEVIER = [
    dict(
        city_name="Richfield", county="Sevier",
        portal_url="https://richfieldcity.com",
        comm_status=2,
        comm_url="https://richfieldcity.com",
        comm_fmt="CivicEngage Dir",
        home_status=2,
        home_url="https://richfieldcity.com",
        home_fmt="CivicEngage Dir",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="CivicEngage BusinessDirectoryii.aspx alongside /161/Business-Licensing. Verify directory completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="Salina", county="Sevier",
        portal_url="https://salinacity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee schedule page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Monroe", county="Sevier",
        portal_url="https://monroecityutah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & renewal info page only; no public active or historical business license roster published."
    ),
    dict(
        city_name="Aurora", county="Sevier",
        portal_url="https://auroracity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Redmond", county="Sevier",
        portal_url="https://redmondtown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Elsinore", county="Sevier",
        portal_url="https://elsinoreutah.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Joseph", county="Sevier",
        portal_url="https://josephtown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Koosharem", county="Sevier",
        portal_url="https://koosharemtown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Sigurd", county="Sevier",
        portal_url="https://sigurdtown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Annabella", county="Sevier",
        portal_url="https://annabellatown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Glenwood", county="Sevier",
        portal_url="https://glenwoodtown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
]

for item in SEVIER:
    upsert_city(**item)
print("Sevier County (11 municipalities) logged!")
