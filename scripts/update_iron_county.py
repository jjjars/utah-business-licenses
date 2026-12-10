#!/usr/bin/env python3
from license_tracker import upsert_city

IRON = [
    dict(
        city_name="Cedar City", county="Iron",
        portal_url="https://cedarcityut.gov",
        comm_status=2,
        comm_url="https://cedarcityut.gov",
        comm_fmt="PDF (Monthly New)",
        home_status=2,
        home_url="https://cedarcityut.gov",
        home_fmt="PDF (Monthly New)",
        past_status=2,
        past_url="https://cedarcityut.gov",
        closures_url="",
        status="In Progress",
        notes="CivicPlus Business Licensing page links to monthly New Business License PDFs in DocumentCenter. Grab direct DocumentCenter/Archive URL on page."
    ),
    dict(
        city_name="Brian Head", county="Iron",
        portal_url="https://utah.gov",
        comm_status=2,
        comm_url="https://utah.gov",
        comm_fmt="Web Directory",
        home_status=2,
        home_url="https://utah.gov",
        home_fmt="Web Directory",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Public Business Directory at /business-directory/ alongside /business-licensing/. Verify completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="Enoch", county="Iron",
        portal_url="https://cityofenoch.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee schedule page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Parowan", county="Iron",
        portal_url="https://parowan.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & renewal portal only; no public active or historical business license roster published."
    ),
    dict(
        city_name="Kanarraville", county="Iron",
        portal_url="https://kanarraville.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Paragonah", county="Iron",
        portal_url="https://paragonah.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
]

for item in IRON:
    upsert_city(**item)
print("Iron County (6 municipalities) logged!")
