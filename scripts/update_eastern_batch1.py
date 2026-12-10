#!/usr/bin/env python3
from license_tracker import upsert_city

EAST_1 = [
    dict(
        city_name="Central Valley", county="Sevier",
        portal_url="https://centralvalleytown.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Price", county="Carbon",
        portal_url="https://pricecityutah.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee schedule page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Helper", county="Carbon",
        portal_url="https://helpercity.net",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & renewal portal only; no public active or historical business license list published."
    ),
    dict(
        city_name="Wellington", county="Carbon",
        portal_url="https://wellingtonutah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee info page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="East Carbon", county="Carbon",
        portal_url="https://eastcarboncity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Scofield", county="Carbon",
        portal_url="https://utah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small mountain town without standalone online license roster; GRAMA request required."
    ),
    dict(
        city_name="Castle Dale", county="Emery",
        portal_url="https://castledaleutah.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Huntington", county="Emery",
        portal_url="https://huntingtonutah.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Ferron", county="Emery",
        portal_url="https://ferroncity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Orangeville", county="Emery",
        portal_url="https://orangevillecity.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small city portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Cleveland", county="Emery",
        portal_url="https://clevelandtown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Elmo", county="Emery",
        portal_url="https://elmotown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Emery", county="Emery",
        portal_url="https://emerytown.org",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
    dict(
        city_name="Green River", county="Emery",
        portal_url="https://greenriverutah.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee schedule page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Moab", county="Grand",
        portal_url="https://moabcity.org",
        comm_status=2,
        comm_url="https://moabcity.org",
        comm_fmt="CivicEngage Dir",
        home_status=2,
        home_url="https://moabcity.org",
        home_fmt="CivicEngage Dir",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="CivicEngage BusinessDirectoryii.aspx alongside /200/Business-Licenses. Verify directory completeness; GRAMA needed for full master & past years."
    ),
    dict(
        city_name="Castle Valley", county="Grand",
        portal_url="https://castlevalleyutah.com",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Small town portal without published business license roster; GRAMA request required."
    ),
]

for item in EAST_1:
    upsert_city(**item)
print("Sevier closed + Carbon, Emery & Grand Counties (16 municipalities) logged!")
