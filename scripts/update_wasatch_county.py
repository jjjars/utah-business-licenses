#!/usr/bin/env python3
from license_tracker import upsert_city

WASATCH = [
    dict(
        city_name="Heber City", county="Wasatch",
        portal_url="https://heberut.gov",
        comm_status=2,
        comm_url="https://heberut.gov",
        comm_fmt="PDF (Active + Monthly)",
        home_status=2,
        home_url="https://heberut.gov",
        home_fmt="PDF (Active + Monthly)",
        past_status=2,
        past_url="https://heberut.gov",
        closures_url="",
        status="In Progress",
        notes="Heber City Business Licensing page links to active business license PDFs & monthly new licenses in DocumentCenter. Grab direct PDF URLs on page."
    ),
    dict(
        city_name="Midway", county="Wasatch",
        portal_url="https://midwaycityut.org",
        comm_status=2,
        comm_url="https://midwaycityut.org",
        comm_fmt="Web Directory",
        home_status=2,
        home_url="https://midwaycityut.org",
        home_fmt="Web Directory",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Public Business Directory at /businesses alongside /business-licensing portal. Verify completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="Daniel", county="Wasatch",
        portal_url="https://danielutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Town application & fee forms only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Hideout", county="Wasatch",
        portal_url="https://hideoututah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Town licensing application & STR info only; no public commercial, home-based, or historical license list."
    ),
    dict(
        city_name="Charleston", county="Wasatch",
        portal_url="https://charlestonutah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Independence", county="Wasatch",
        portal_url="https://independenceut.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Wallsburg", county="Wasatch",
        portal_url="https://wallsburgutah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
]

for item in WASATCH:
    upsert_city(**item)
print("Wasatch County (7 municipalities) logged!")
