CREATE TABLE utah_municipal_license_sources (
    city_id INTEGER PRIMARY KEY AUTOINCREMENT,
    city_name TEXT NOT NULL,
    county TEXT NOT NULL,
    licensing_portal_url TEXT,
    has_current_commercial INTEGER DEFAULT 0,
    current_commercial_url TEXT,
    current_commercial_format TEXT,
    has_current_home INTEGER DEFAULT 0,
    current_home_url TEXT,
    current_home_format TEXT,
    has_past_licenses INTEGER DEFAULT 0,
    past_licenses_url TEXT,
    closures_or_new_url TEXT,
    checklist_status TEXT DEFAULT 'Pending',
    missing_items_notes TEXT,
    last_verified_date TEXT
, hand_verified INTEGER DEFAULT 0, parcel_count INTEGER DEFAULT 0);
CREATE TABLE sqlite_sequence(name,seq);
CREATE TABLE activity_log (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            logged_at TEXT NOT NULL,
            city_id INTEGER,
            city_name TEXT,
            county TEXT,
            status TEXT,
            summary TEXT
        );
CREATE TRIGGER trg_log_city_update
        AFTER UPDATE ON utah_municipal_license_sources
        FOR EACH ROW
        WHEN NEW.checklist_status != 'Pending' OR OLD.checklist_status != 'Pending'
        BEGIN
            INSERT INTO activity_log (logged_at, city_id, city_name, county, status, summary)
            VALUES (
                datetime('now', 'localtime'),
                NEW.city_id,
                NEW.city_name,
                NEW.county,
                NEW.checklist_status,
                COALESCE(NULLIF(NEW.current_commercial_format, ''), 'No File') || ' - ' || COALESCE(substr(NEW.missing_items_notes, 1, 140), '')
            );
        END;
