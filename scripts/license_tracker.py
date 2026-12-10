#!/usr/bin/env python3
import sqlite3
import sys
from datetime import date
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "utah_city_links.db"
EXPORT_MD = BASE_DIR / "exports" / "CHECKLIST.md"

def get_conn():
    return sqlite3.connect(DB_PATH)

def upsert_city(city_name, county, portal_url="", comm_status=0, comm_url="", comm_fmt="",
                home_status=0, home_url="", home_fmt="", past_status=0, past_url="",
                closures_url="", status="In Progress", notes=""):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT city_id FROM utah_municipal_license_sources WHERE lower(city_name)=lower(?) AND lower(county)=lower(?)", (city_name, county))
    row = cur.fetchone()
    today = date.today().isoformat()
    if row:
        cur.execute("""
            UPDATE utah_municipal_license_sources
            SET licensing_portal_url = COALESCE(NULLIF(?, ''), licensing_portal_url),
                has_current_commercial = CASE WHEN ? != 0 THEN ? ELSE has_current_commercial END,
                current_commercial_url = COALESCE(NULLIF(?, ''), current_commercial_url),
                current_commercial_format = COALESCE(NULLIF(?, ''), current_commercial_format),
                has_current_home = CASE WHEN ? != 0 THEN ? ELSE has_current_home END,
                current_home_url = COALESCE(NULLIF(?, ''), current_home_url),
                current_home_format = COALESCE(NULLIF(?, ''), current_home_format),
                has_past_licenses = CASE WHEN ? != 0 THEN ? ELSE has_past_licenses END,
                past_licenses_url = COALESCE(NULLIF(?, ''), past_licenses_url),
                closures_or_new_url = COALESCE(NULLIF(?, ''), closures_or_new_url),
                checklist_status = ?,
                missing_items_notes = COALESCE(NULLIF(?, ''), missing_items_notes),
                last_verified_date = ?
            WHERE city_id = ?
        """, (portal_url, comm_status, comm_status, comm_url, comm_fmt,
              home_status, home_status, home_url, home_fmt,
              past_status, past_status, past_url, closures_url,
              status, notes, today, row[0]))
    else:
        cur.execute("""
            INSERT INTO utah_municipal_license_sources (
                city_name, county, licensing_portal_url,
                has_current_commercial, current_commercial_url, current_commercial_format,
                has_current_home, current_home_url, current_home_format,
                has_past_licenses, past_licenses_url, closures_or_new_url,
                checklist_status, missing_items_notes, last_verified_date
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (city_name, county, portal_url,
              comm_status, comm_url, comm_fmt,
              home_status, home_url, home_fmt,
              past_status, past_url, closures_url,
              status, notes, today))
    conn.commit()
    conn.close()
    export_checklist()

def badge(code):
    return {0: "[ ] Missing", 1: "[x] Found", 2: "[~] Combined/Partial", 3: "[!] GRAMA/None"}.get(code, "[ ]")

def export_checklist():
    conn = get_conn()
    rows = conn.execute("""
        SELECT city_name, county, licensing_portal_url,
               has_current_commercial, current_commercial_url,
               has_current_home, current_home_url,
               has_past_licenses, past_licenses_url, closures_or_new_url,
               checklist_status, missing_items_notes, last_verified_date
        FROM utah_municipal_license_sources
        ORDER BY county, city_name
    """).fetchall()
    conn.close()

    lines = [
        "# Utah Municipal Business License Link Checklist\n",
        f"_Last Updated: {date.today().isoformat()} | Total Cities Tracked: {len(rows)}_\n\n",
        "| City | County | Status | Commercial | Home-Based | Past / Closures | Missing Dots / Notes |\n",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n"
    ]
    for r in rows:
        city, county, portal, c_st, c_url, h_st, h_url, p_st, p_url, cl_url, st, notes, dt = r
        c_cell = f"{badge(c_st)} ([link]({c_url}))" if c_url else badge(c_st)
        h_cell = f"{badge(h_st)} ([link]({h_url}))" if h_url else badge(h_st)
        p_links = []
        if p_url: p_links.append(f"[past]({p_url})")
        if cl_url: p_links.append(f"[closures]({cl_url})")
        p_cell = f"{badge(p_st)} ({', '.join(p_links)})" if p_links else badge(p_st)
        city_cell = f"[{city}]({portal})" if portal else city
        lines.append(f"| **{city_cell}** | {county} | {st} | {c_cell} | {h_cell} | {p_cell} | {notes or ''} |\n")

    EXPORT_MD.write_text("".join(lines))
    print(f"Updated checklist written to {EXPORT_MD}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "seed-riverton":
        upsert_city(
            city_name="Riverton",
            county="Salt Lake",
            portal_url="https://rivertonutah.gov",
            comm_status=1,
            comm_url="https://rivertonutah.gov",
            comm_fmt="XLSX",
            home_status=1,
            home_url="https://rivertonutah.gov",
            home_fmt="XLSX",
            past_status=2,
            past_url="",
            closures_url="https://rivertonutah.gov",
            status="In Progress",
            notes="Current commercial (708) & home (1314) XLSX found. Need older monthly XLSX URLs via Wayback/pattern probe."
        )
    else:
        export_checklist()
