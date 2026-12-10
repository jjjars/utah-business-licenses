#!/usr/bin/env python3
import sqlite3
from datetime import date
from license_tracker import upsert_city, export_checklist, DB_PATH

# 1. Save verified findings for Holladay, South Salt Lake, and Millcreek
upsert_city(
    city_name="Holladay",
    county="Salt Lake",
    portal_url="https://holladayut.gov/departments/economic_development/business_licensing/new_business_licenses_by_month.php",
    comm_status=2,
    comm_url="https://holladayut.gov/departments/economic_development/business_licensing/new_business_licenses_by_month.php",
    comm_fmt="PDF (Monthly New)",
    home_status=2,
    home_url="https://holladayut.gov/departments/economic_development/business_licensing/new_business_licenses_by_month.php",
    home_fmt="PDF (Monthly New)",
    past_status=1,
    past_url="https://holladayut.gov/departments/economic_development/business_licensing/new_business_licenses_by_month.php",
    closures_url="",
    status="In Progress",
    notes="Verified 76 monthly New Business License PDFs (Jan 2020 - Apr 2026) in Revize Document Center. Missing full active master roster & closures (GRAMA needed)."
)

upsert_city(
    city_name="South Salt Lake",
    county="Salt Lake",
    portal_url="https://sslc.gov/Archive.aspx?AMID=43",
    comm_status=2,
    comm_url="https://sslc.gov/Archive.aspx?AMID=43",
    comm_fmt="PDF (Active + Monthly)",
    home_status=2,
    home_url="https://sslc.gov/Archive.aspx?AMID=43",
    home_fmt="PDF (Active + Monthly)",
    past_status=1,
    past_url="https://sslc.gov/Archive.aspx?AMID=43",
    closures_url="",
    status="Links Complete",
    notes="Verified Archive.aspx?AMID=43 has 'All Active Businesses - As of October 22, 2026 (PDF)' PLUS monthly New Business List PDFs back to Jan 2021."
)

upsert_city(
    city_name="Millcreek",
    county="Salt Lake",
    portal_url="https://millcreekut.gov/457/Business-Licensing",
    comm_status=3,
    comm_url="",
    comm_fmt="",
    home_status=3,
    home_url="",
    home_fmt="",
    past_status=3,
    past_url="",
    closures_url="",
    status="GRAMA Required",
    notes="Verified /457/Business-Licensing is application/iWorQ info only (BusinessDirectoryii.aspx is a 42-item county resource directory, not businesses). GRAMA needed."
)

# 2. Reset Murray and Cottonwood Heights cleanly to Pending (remove utah.gov pollution)
conn = sqlite3.connect(DB_PATH)
conn.execute("""
    UPDATE utah_municipal_license_sources
    SET licensing_portal_url = NULL,
        has_current_commercial = 0, current_commercial_url = NULL, current_commercial_format = NULL,
        has_current_home = 0, current_home_url = NULL, current_home_format = NULL,
        has_past_licenses = 0, past_licenses_url = NULL, closures_or_new_url = NULL,
        checklist_status = 'Pending',
        missing_items_notes = 'Needs portal, commercial, home-based, and past/closure URLs',
        last_verified_date = ?
    WHERE city_name IN ('Murray', 'Cottonwood Heights') AND county = 'Salt Lake'
""", (date.today().isoformat(),))
conn.commit()
conn.close()
export_checklist()
print("Cleaned up all 5 cities and updated CHECKLIST.md!")
