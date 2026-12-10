#!/usr/bin/env python3
import sqlite3
from pathlib import Path
from license_tracker import upsert_city, export_checklist, DB_PATH

# 1. Restore Riverton's exact full URLs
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

# 2. All Utah incorporated municipalities grouped by county
UTAH_CITIES = {
    "Beaver": ["Beaver", "Milford", "Minersville"],
    "Box Elder": ["Bear River City", "Brigham City", "Corinne", "Deweyville", "Elwood", "Fielding", "Garland", "Honeyville", "Howell", "Mantua", "Perry", "Plymouth", "Portage", "Snowville", "Tremonton", "Willard"],
    "Cache": ["Amalga", "Clarkston", "Cornish", "Hyde Park", "Hyrum", "Lewiston", "Logan", "Mendon", "Millville", "Newton", "Nibley", "North Logan", "Paradise", "Providence", "Richmond", "River Heights", "Smithfield", "Trenton", "Wellsville"],
    "Carbon": ["East Carbon", "Helper", "Price", "Scofield", "Wellington"],
    "Daggett": ["Dutch John", "Manila"],
    "Davis": ["Bountiful", "Centerville", "Clearfield", "Clinton", "Farmington", "Fruit Heights", "Kaysville", "Layton", "North Salt Lake", "South Weber", "Sunset", "Syracuse", "West Bountiful", "West Point", "Woods Cross"],
    "Duchesne": ["Altamont", "Duchesne", "Myton", "Roosevelt", "Tabiona"],
    "Emery": ["Castle Dale", "Clawson", "Cleveland", "Elmo", "Emery", "Ferron", "Green River", "Huntington", "Orangeville"],
    "Garfield": ["Antimony", "Boulder", "Bryce Canyon City", "Cannonville", "Escalante", "Hatch", "Henrieville", "Panguitch", "Tropic"],
    "Grand": ["Castle Valley", "Moab"],
    "Iron": ["Brian Head", "Cedar City", "Enoch", "Kanarraville", "Paragonah", "Parowan"],
    "Juab": ["Eureka", "Levan", "Mona", "Nephi", "Rocky Ridge"],
    "Kane": ["Alton", "Big Water", "Glendale", "Kanab", "Orderville"],
    "Millard": ["Delta", "Fillmore", "Hinckley", "Holden", "Kanosh", "Leamington", "Lynndyl", "Meadow", "Oak City", "Scipio"],
    "Morgan": ["Morgan"],
    "Piute": ["Circleville", "Junction", "Kingston", "Marysvale"],
    "Rich": ["Garden City", "Laketown", "Randolph", "Woodruff"],
    "Salt Lake": ["Alta", "Bluffdale", "Brighton", "Cottonwood Heights", "Draper", "Herriman", "Holladay", "Midvale", "Millcreek", "Murray", "Riverton", "Salt Lake City", "Sandy", "South Jordan", "South Salt Lake", "Taylorsville", "West Jordan", "West Valley City"],
    "San Juan": ["Blanding", "Bluff", "Monticello"],
    "Sanpete": ["Centerfield", "Ephraim", "Fairview", "Fayette", "Fountain Green", "Gunnison", "Manti", "Mayfield", "Moroni", "Mount Pleasant", "Spring City", "Sterling", "Wales"],
    "Sevier": ["Annabella", "Aurora", "Central Valley", "Elsinore", "Glenwood", "Joseph", "Koosharem", "Monroe", "Redmond", "Richfield", "Salina", "Sigurd"],
    "Summit": ["Coalville", "Francis", "Henefer", "Kamas", "Oakley", "Park City"],
    "Tooele": ["Erda", "Grantsville", "Lake Point", "Ophir", "Rush Valley", "Stockton", "Tooele", "Vernon", "Wendover"],
    "Uintah": ["Ballard", "Naples", "Vernal"],
    "Utah": ["Alpine", "American Fork", "Cedar Fort", "Cedar Hills", "Draper", "Eagle Mountain", "Elk Ridge", "Fairfield", "Genola", "Goshen", "Highland", "Lehi", "Lindon", "Mapleton", "Orem", "Payson", "Pleasant Grove", "Provo", "Salem", "Santaquin", "Saratoga Springs", "Spanish Fork", "Spring Lake", "Springville", "Vineyard", "Woodland Hills"],
    "Wasatch": ["Charleston", "Daniel", "Heber City", "Hideout", "Independence", "Interlaken", "Midway", "Wallsburg"],
    "Washington": ["Apple Valley", "Enterprise", "Hildale", "Hurricane", "Ivins", "La Verkin", "Leeds", "New Harmony", "Rockville", "Santa Clara", "Springdale", "St. George", "Toquerville", "Virgin", "Washington"],
    "Wayne": ["Bicknell", "Hanksville", "Loa", "Lyman", "Torrey"],
    "Weber": ["Farr West", "Harrisville", "Hooper", "Huntsville", "Marriott-Slaterville", "North Ogden", "Ogden", "Plain City", "Pleasant View", "Riverdale", "Roy", "South Ogden", "Uintah", "Washington Terrace", "West Haven"]
}

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
added = 0
for county, cities in UTAH_CITIES.items():
    for city in cities:
        cur.execute("SELECT 1 FROM utah_municipal_license_sources WHERE lower(city_name)=lower(?) AND lower(county)=lower(?)", (city, county))
        if not cur.fetchone():
            cur.execute("""
                INSERT INTO utah_municipal_license_sources (city_name, county, checklist_status, missing_items_notes)
                VALUES (?, ?, 'Pending', 'Needs portal, commercial, home-based, and past/closure URLs')
            """, (city, county))
            added += 1
conn.commit()
conn.close()
print(f"Seeded {added} new Utah municipalities.")
export_checklist()
