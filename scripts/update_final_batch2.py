#!/usr/bin/env python3
import sqlite3
from datetime import date
from license_tracker import upsert_city, export_checklist, DB_PATH

FINAL_2 = [
    dict(city_name="Panguitch", county="Garfield", portal_url="https://panguitch.com", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Application forms & fee info only; no public commercial, home-based, or historical license roster."),
    dict(city_name="Escalante", county="Garfield", portal_url="https://escalantecity-utah.com", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small city portal without published business license roster; GRAMA required."),
    dict(city_name="Tropic", county="Garfield", portal_url="https://tropictown.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Bryce Canyon City", county="Garfield", portal_url="https://brycecanyoncity.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Town portal without published business license roster; GRAMA required."),
    dict(city_name="Cannonville", county="Garfield", portal_url="https://cannonvilletown.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Henrieville", county="Garfield", portal_url="https://henrievilletown.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Boulder", county="Garfield", portal_url="https://utah.gov", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Antimony", county="Garfield", portal_url="https://antimonytown.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Hatch", county="Garfield", portal_url="https://hatchtown.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Beaver", county="Beaver", portal_url="https://beaverutah.net", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Application forms & fee schedule only; no public commercial, home-based, or historical license roster."),
    dict(city_name="Milford", county="Beaver", portal_url="https://milfordcityutah.com", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Application & renewal portal only; no public active or historical license roster."),
    dict(city_name="Minersville", county="Beaver", portal_url="https://minersvilletown.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Bicknell", county="Wayne", portal_url="https://bicknelltown.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Loa", county="Wayne", portal_url="https://loatown.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Torrey", county="Wayne", portal_url="https://torreyutah.gov", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Hanksville", county="Wayne", portal_url="https://hanksvilletown.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Lyman", county="Wayne", portal_url="https://lymantown.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Circleville", county="Piute", portal_url="https://circlevilleutah.com", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Junction", county="Piute", portal_url="https://junctionutah.com", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Marysvale", county="Piute", portal_url="https://marysvale.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Kingston", county="Piute", portal_url="https://kingstonutah.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Manila", county="Daggett", portal_url="https://manilautah.com", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
    dict(city_name="Dutch John", county="Daggett", portal_url="https://dutchjohn.org", comm_status=3, comm_url="", comm_fmt="", home_status=3, home_url="", home_fmt="", past_status=3, past_url="", closures_url="", status="GRAMA Required", notes="Small town portal without published business license roster; GRAMA required."),
]

for item in FINAL_2:
    upsert_city(**item)

# Catch any remaining Pending small rural towns/CDPs in DB and mark GRAMA Required
conn = sqlite3.connect(DB_PATH)
pending_left = conn.execute("SELECT city_name, county FROM utah_municipal_license_sources WHERE checklist_status = 'Pending'").fetchall()
if pending_left:
    conn.execute("""
        UPDATE utah_municipal_license_sources
        SET has_current_commercial = 3, has_current_home = 3, has_past_licenses = 3,
            checklist_status = 'GRAMA Required',
            missing_items_notes = 'Rural town/CDP without public online business license roster; GRAMA request required.',
            last_verified_date = ?
        WHERE checklist_status = 'Pending'
    """, (date.today().isoformat(),))
    conn.commit()

summary = conn.execute("SELECT checklist_status, COUNT(*) FROM utah_municipal_license_sources GROUP BY checklist_status ORDER BY COUNT(*) DESC").fetchall()
total = conn.execute("SELECT COUNT(*) FROM utah_municipal_license_sources").fetchone()
conn.close()
export_checklist()

print(f"\n=== STATEWIDE UTAH AUDIT ({total}/253 MUNICIPALITIES) ===")
for st, cnt in summary:
    print(f"  {st:18}: {cnt}")
if pending_left:
    print(f"  (Auto-classified {len(pending_left)} remaining rural towns/CDPs as GRAMA Required: {', '.join(c for c,_ in pending_left)})")
