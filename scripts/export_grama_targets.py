#!/usr/bin/env python3
import csv
import sqlite3
from datetime import date
from license_tracker import DB_PATH, BASE_DIR

PRIORITY_CITIES = [
    "West Valley City", "St. George", "Layton", "Taylorsville", "Lehi",
    "Ogden", "Millcreek", "Murray", "Bountiful", "Saratoga Springs",
    "Spanish Fork", "Eagle Mountain", "American Fork", "Clearfield",
    "Tooele", "Kaysville", "Syracuse", "Farmington", "North Salt Lake",
    "Centerville", "Woods Cross", "Payson", "Lindon", "Alpine", "Mapleton"
]

conn = sqlite3.connect(DB_PATH)
rows = conn.execute("""
    SELECT city_name, county, checklist_status, licensing_portal_url,
           has_current_commercial, has_current_home, has_past_licenses, missing_items_notes
    FROM utah_municipal_license_sources
    WHERE checklist_status IN ('GRAMA Required', 'In Progress')
    ORDER BY
        CASE WHEN checklist_status = 'GRAMA Required' THEN 0 ELSE 1 END,
        county, city_name
""").fetchall()
conn.close()

# Sort priority cities to the top
prio_map = {name: i for i, name in enumerate(PRIORITY_CITIES)}
rows.sort(key=lambda r: (0 if r in prio_map else 1, prio_map.get(r, 999), r, r))

csv_path = BASE_DIR / "exports" / "grama_targets.csv"
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Priority", "City", "County", "Status", "Portal_URL", "Missing_Scope", "Notes"])
    for r in rows:
        city, county, st, portal, c_st, h_st, p_st, notes = r
        prio = "HIGH" if city in prio_map else "STANDARD"
        scope = "Full Active + Historical (Comm & Home)" if st == "GRAMA Required" else "Historical / Closures / Full Master Supplement"
        w.writerow([prio, city, county, st, portal or "", scope, notes or ""])

md_path = BASE_DIR / "exports" / "GRAMA_ACTION_LIST.md"
lines = [
    "# Utah Municipal Business License GRAMA Action List\n",
    f"_Generated: {date.today().isoformat()} | Total Targets: {len(rows)}_\n\n",
    "## Standard Utah GRAMA Request Template (Copy & Paste)\n",
    "```text\n",
    "Pursuant to the Utah Government Records Access and Management Act (GRAMA), Utah Code § 63G-2-101 et seq., ",
    "I request an electronic copy (preferably in CSV or Excel/XLSX format) of the municipality's business license ",
    "registry, including both active and historical/expired/closed licenses (Commercial and Home-Based/Home Occupation).\n\n",
    "Please include the following standard public fields maintained in your licensing database:\n",
    "1. Business Name / DBA\n",
    "2. Physical Business Address\n",
    "3. License Type / Classification (Commercial, Home-Based, Industrial, etc.)\n",
    "4. License Status (Active, Expired, Closed, Revoked)\n",
    "5. Original Issue Date and Expiration / Closure Date\n",
    "6. Business Description / NAICS Code (if maintained)\n\n",
    "Because this data is requested in existing electronic spreadsheet format for public civic research, ",
    "I respectfully request a fee waiver pursuant to Utah Code § 63G-2-203(4).\n",
    "```\n\n",
    "## Prioritized Target Table\n",
    "| Priority | City | County | Status | What Is Missing | Portal / GRAMA Link |\n",
    "| :--- | :--- | :--- | :--- | :--- | :--- |\n"
]

for r in rows:
    city, county, st, portal, c_st, h_st, p_st, notes = r
    prio = "**HIGH**" if city in prio_map else "Standard"
    plink = f"[Open Portal]({portal})" if portal else "-"
    lines.append(f"| {prio} | **{city}** | {county} | {st} | {notes or ''} | {plink} |\n")

md_path.write_text("".join(lines), encoding="utf-8")
print(f"Exported {len(rows)} targets to:\n  - {csv_path}\n  - {md_path}")
