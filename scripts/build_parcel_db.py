#!/usr/bin/env python3
import csv
import re
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "raw_downloads" / "parcels" / "utah_statewide_parcels.csv"
DB_PATH = BASE_DIR / "data" / "utah_parcels.db"

DIR_MAP = {"NORTH": "N", "SOUTH": "S", "EAST": "E", "WEST": "W"}
TYPE_MAP = {
    "STREET": "ST", "AVENUE": "AVE", "ROAD": "RD", "DRIVE": "DR",
    "BOULEVARD": "BLVD", "LANE": "LN", "COURT": "CT", "CIRCLE": "CIR",
    "PARKWAY": "PKWY", "HIGHWAY": "HWY", "PLACE": "PL", "WAY": "WAY", "SUITE": "STE"
}

def norm_addr(raw):
    if not raw:
        return ""
    s = re.sub(r"[^A-Z0-9\s]", " ", raw.upper()).strip()
    tokens = []
    for t in s.split():
        if t in DIR_MAP:
            tokens.append(DIR_MAP[t])
        elif t in TYPE_MAP:
            tokens.append(TYPE_MAP[t])
        else:
            tokens.append(t)
    return " ".join(tokens)

def main():
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode = OFF")
    conn.execute("PRAGMA synchronous = OFF")
    conn.execute("""
        CREATE TABLE statewide_parcels (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            parcel_id TEXT,
            account_number TEXT,
            raw_address TEXT,
            norm_address TEXT,
            city TEXT,
            county TEXT,
            zip_code TEXT,
            ownership_type TEXT,
            shape_area REAL
        )
    """)

    batch = []
    count = 0
    with open(CSV_PATH, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            raw_a = (row.get("Address") or "").strip()
            city = (row.get("City") or "").strip()
            cnty = (row.get("County") or "").strip()
            try:
                area = float(row.get("Shape__Area") or 0)
            except ValueError:
                area = 0.0
            batch.append((
                (row.get("Parcel Id") or "").strip(),
                (row.get("Account Number") or "").strip(),
                raw_a,
                norm_addr(raw_a),
                city,
                cnty,
                (row.get("Zip Code") or "").strip(),
                (row.get("Generalized Ownership Type") or "").strip(),
                area
            ))
            count += 1
            if len(batch) >= 50000:
                conn.executemany("""
                    INSERT INTO statewide_parcels
                    (parcel_id, account_number, raw_address, norm_address, city, county, zip_code, ownership_type, shape_area)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, batch)
                batch.clear()
                print(f"  Inserted {count:,} parcels...")

    if batch:
        conn.executemany("""
            INSERT INTO statewide_parcels
            (parcel_id, account_number, raw_address, norm_address, city, county, zip_code, ownership_type, shape_area)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, batch)

    print("Creating address & county indexes...")
    conn.execute("CREATE INDEX idx_parcel_norm_addr ON statewide_parcels(norm_address)")
    conn.execute("CREATE INDEX idx_parcel_county_city ON statewide_parcels(county, city)")
    conn.commit()
    conn.close()
    print(f"Done! Indexed {count:,} statewide parcels into {DB_PATH}")

if __name__ == "__main__":
    main()
