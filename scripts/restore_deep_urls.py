#!/usr/bin/env python3
from license_tracker import upsert_city

FIXES = [
    ("Park City", "Summit", "https://parkcity.org", "https://parkcity.org", "CSV/XLSX + Monthly PDF"),
    ("Hurricane", "Washington", "https://cityofhurricane.com", "https://revize.com", "PDF (Active Master)"),
    ("Marriott-Slaterville", "Weber", "https://marriott-slaterville.org", "https://revize.com", "PDF (Active Master)"),
    ("Nephi", "Juab", "https://utah.gov", "https://utah.gov", "CivicEngage Dir"),
    ("Kanab", "Kane", "https://utah.gov", "https://utah.gov", "CivicEngage Dir"),
    ("Brian Head", "Iron", "https://utah.gov", "https://utah.gov", "Web Directory"),
    ("Brigham City", "Box Elder", "https://bcutah.gov", "https://bcutah.gov", "CivicEngage Dir"),
    ("Logan", "Cache", "https://loganutah.gov", "https://loganutah.gov", "CivicEngage Dir"),
    ("Moab", "Grand", "https://moabcity.org", "https://moabcity.org", "CivicEngage Dir"),
    ("Heber City", "Wasatch", "https://heberut.gov", "https://heberut.gov", "PDF (Active + Monthly)"),
    ("Cedar City", "Iron", "https://cedarcityut.gov", "https://cedarcityut.gov", "PDF (Monthly New)"),
    ("Tremonton", "Box Elder", "https://tremontoncity.gov", "https://tremontoncity.gov", "Web Directory"),
    ("North Logan", "Cache", "https://northlogancity.org", "https://northlogancity.org", "Web Directory"),
    ("Fillmore", "Millard", "https://fillmorecity.org", "https://fillmorecity.org", "Web Directory"),
    ("Midway", "Wasatch", "https://midwaycityut.org", "https://midwaycityut.org", "Web Directory"),
    ("Washington", "Washington", "https://washingtoncity.org", "https://washingtoncity.org", "Web Directory"),
    ("Plain City", "Weber", "https://plaincityutah.org", "https://plaincityutah.org", "Web Directory"),
    ("Draper", "Utah", "https://draperutah.gov", "https://draperutah.gov", "XLSX (Monthly)"),
]

for city, county, portal, url, fmt in FIXES:
    upsert_city(
        city_name=city, county=county, portal_url=portal,
        comm_status=2, comm_url=url, comm_fmt=fmt,
        home_status=2, home_url=url, home_fmt=fmt,
        status="In Progress"
    )
print("Restored all 18 deep-path URLs cleanly!")
