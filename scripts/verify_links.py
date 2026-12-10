#!/usr/bin/env python3
import sqlite3
import sys
from datetime import date
from pathlib import Path
from license_tracker import DB_PATH, export_checklist

def show_queue(county=None):
    conn = sqlite3.connect(DB_PATH)
    query = """
        SELECT city_id, city_name, county, checklist_status,
               licensing_portal_url, current_commercial_url,
               current_home_url, past_licenses_url, closures_or_new_url,
               missing_items_notes
        FROM utah_municipal_license_sources
        WHERE checklist_status != 'Pending'
    """
    params = []
    if county:
        query += " AND lower(county) = lower(?)"
        params.append(county)
    query += " ORDER BY county, city_name"
    rows = conn.execute(query, params).fetchall()
    conn.close()

    print(f"\n=== VERIFICATION QUEUE ({len(rows)} cities) ===\n")
    for r in rows:
        cid, city, cnty, st, portal, comm, home, past, clos, notes = r
        print(f"[{cid}] {city} ({cnty} County) — Status: {st}")
        print(f"    Portal:     {portal or '(none)'}")
        print(f"    Commercial: {comm or '(none)'}")
        print(f"    Home-Based: {home or '(none)'}")
        print(f"    Past/Arch:  {past or '(none)'}")
        if clos:
            print(f"    Closures:   {clos}")
        print(f"    Notes:      {notes or ''}\n")

def verify_city(city_name):
    conn = sqlite3.connect(DB_PATH)
    row = conn.execute(
        "SELECT city_id, city_name, county, checklist_status, licensing_portal_url, current_commercial_url, current_home_url, past_licenses_url, missing_items_notes FROM utah_municipal_license_sources WHERE lower(city_name) = lower(?)",
        (city_name,)
    ).fetchone()
    if not row:
        print(f"City '{city_name}' not found.")
        conn.close()
        return

    cid, city, cnty, st, portal, comm, home, past, notes = row
    print(f"\nVerifying: {city} ({cnty}) | Current Status: {st}")
    print(f"  1) Portal:     {portal}")
    print(f"  2) Commercial: {comm}")
    print(f"  3) Home-Based: {home}")
    print(f"  4) Past:       {past}")
    print(f"  5) Notes:      {notes}\n")

    new_portal = input("New Portal URL (Enter to keep): ").strip()
    new_comm   = input("New Commercial URL (Enter to keep): ").strip()
    new_home   = input("New Home-Based URL (Enter to keep): ").strip()
    new_past   = input("New Past URL (Enter to keep): ").strip()
    print("Status options: [1] Verified / Links Complete  [2] In Progress  [3] GRAMA Required  [Enter] Keep")
    st_pick = input("Select status: ").strip()
    st_map = {"1": "Links Complete", "2": "In Progress", "3": "GRAMA Required"}
    new_status = st_map.get(st_pick, st)
    new_notes = input("Update Missing Dots / Notes (Enter to keep): ").strip()

    conn.execute("""
        UPDATE utah_municipal_license_sources
        SET licensing_portal_url = COALESCE(NULLIF(?, ''), licensing_portal_url),
            current_commercial_url = COALESCE(NULLIF(?, ''), current_commercial_url),
            current_home_url = COALESCE(NULLIF(?, ''), current_home_url),
            past_licenses_url = COALESCE(NULLIF(?, ''), past_licenses_url),
            checklist_status = ?,
            missing_items_notes = COALESCE(NULLIF(?, ''), missing_items_notes),
            last_verified_date = ?
        WHERE city_id = ?
    """, (new_portal, new_comm, new_home, new_past, new_status, new_notes, date.today().isoformat(), cid))
    conn.commit()
    conn.close()
    export_checklist()
    print(f"Saved updates for {city}!\n")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "edit" and len(sys.argv) > 2:
        verify_city(" ".join(sys.argv[2:]))
    else:
        county_arg = sys.argv[1] if len(sys.argv) > 1 else None
        show_queue(county_arg)
