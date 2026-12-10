#!/usr/bin/env python3
from license_tracker import upsert_city

WEBER_1 = [
    dict(
        city_name="Roy", county="Weber",
        portal_url="https://www.royutah.gov/departments/business_licensing.php",
        comm_status=2,
        comm_url="https://cms7files1.revize.com/roycityut/community/Website%20Business%20List%2005-06-2025.pdf",
        comm_fmt="PDF (Active Master)",
        home_status=2,
        home_url="https://cms7files1.revize.com/roycityut/community/Website%20Business%20List%2005-06-2025.pdf",
        home_fmt="PDF (Active Master)",
        past_status=3, past_url="", closures_url="",
        status="In Progress",
        notes="Active categorized PDF roster (Name, Location, Phone, Description; covers Commercial & Home Occupations). Check Revize for 2026 PDF & past years."
    ),
    dict(
        city_name="Ogden", county="Weber",
        portal_url="https://www.ogdencity.gov/195/Business-Licensing",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="OneStop renewal/application portal only (businesslicense@ogdencity.gov); no public active or past license roster published."
    ),
    dict(
        city_name="North Ogden", county="Weber",
        portal_url="https://www.northogdencity.com/departments/business_licenses/index.php",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & licensing info page only; no public commercial, home-based, or historical license list."
    ),
    dict(
        city_name="South Ogden", county="Weber",
        portal_url="https://www.southogdencity.com/business_license.php",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms only (note: home-based licenses are optional/free upon request); no public license list."
    ),
    dict(
        city_name="Riverdale", county="Weber",
        portal_url="https://www.riverdaleutah.gov/business/business_licenses.php",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Online renewal & fee schedule page only; no public active or historical business license roster."
    ),
    dict(
        city_name="West Haven", county="Weber",
        portal_url="https://www.westhavenut.gov/departments/community_development/business_licensing.php",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application & fee schedule page only; no public commercial, home-based, or historical license roster."
    ),
    dict(
        city_name="Pleasant View", county="Weber",
        portal_url="https://www.pleasantviewcity.com/i_w_a_n_t_t_o/apply_for/business_license",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application portal only; no public commercial, home-based, or historical license list published."
    ),
    dict(
        city_name="Farr West", county="Weber",
        portal_url="https://farrwestcity.net/business-licenses.html",
        comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="",
        status="GRAMA Required",
        notes="Application forms & fee info only; no public active or historical business license list published."
    ),
]

for item in WEBER_1:
    upsert_city(**item)
print("Weber County Batch 1 (8 cities) logged!")
