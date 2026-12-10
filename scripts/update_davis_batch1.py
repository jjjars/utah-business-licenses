#!/usr/bin/env python3
from license_tracker import upsert_city

BATCH_1 = [
    dict(
        city_name="Sunset", county="Davis",
        portal_url="https://sunsetut.gov/business-license/",
        comm_status=2, comm_url="https://sunsetut.gov/business-license/", comm_fmt="Web Directory",
        home_status=2, home_url="https://sunsetut.gov/business-license/", home_fmt="Web Directory",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Business license page includes current local business directory data. Missing historical archives & full CSV export (GRAMA needed)."
    ),
    dict(
        city_name="South Weber", county="Davis",
        portal_url="https://southwebercity.gov/forms/",
        comm_status=3, comm_url="", comm_fmt="",
        home_status=3, home_url="", home_fmt="",
        past_status=2, past_url="https://southwebercity.com/wp-content/uploads/Active-Business-Licenses-2017-website-1.pdf", closures_url="",
        status="In Progress",
        notes="Legacy 2017 Active Business Licenses PDF (Name, Class, Lic #, Owner, Address, Phone). Current applications use CivicReview; GRAMA needed for 2026 list."
    ),
    dict(
        city_name="Kaysville", county="Davis",
        portal_url="https://kaysville.gov",
        comm_status=2, comm_url="https://kaysville.gov", comm_fmt="CivicPlus Dir",
        home_status=2, home_url="https://kaysville.gov", home_fmt="CivicPlus Dir",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Has /35/Business directory link alongside /183/Business-Licensing. Verify directory completeness; GRAMA needed for full master roster & past years."
    ),
    dict(
        city_name="Syracuse", county="Davis",
        portal_url="https://syracuseut.gov/161/Business-Licensing",
        comm_status=2, comm_url="https://syracuseut.gov", comm_fmt="CivicPlus Dir",
        home_status=2, home_url="https://syracuseut.gov", home_fmt="CivicPlus Dir",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Has /35/Business directory link alongside /161/Business-Licensing. Verify directory completeness; GRAMA needed for full master roster & past years."
    ),
    dict(
        city_name="Layton", county="Davis",
        portal_url="https://laytoncityutah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="CityInspect application/renewal portal only (businesslicensing@laytoncityutah.gov); no public active or past license list."
    ),
    dict(
        city_name="Bountiful", county="Davis",
        portal_url="https://www.bountiful.gov/193/Business-Licensing",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="CityInspect application/renewal portal only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Farmington", county="Davis",
        portal_url="https://utah.gov",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & registration guide portal only; no current public active or historical license roster published."
    ),
    dict(
        city_name="Clearfield", county="Davis",
        portal_url="https://clearfield.city",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Applications & fee schedule portal only (~700 commercial businesses noted); GRAMA required for license roster."
    ),
]

for item in BATCH_1:
    upsert_city(**item)
print("Davis County Batch 1 (8 cities) logged!")
