#!/usr/bin/env python3
import html
import sqlite3
import urllib.parse
from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer
from license_tracker import DB_PATH, BASE_DIR, export_checklist

PARCEL_DB = BASE_DIR / "data" / "utah_parcels.db"
STATUS_OPTS = ["Pending", "In Progress", "Links Complete", "GRAMA Required"]
FLAG_OPTS = [(0, "0 - Missing"), (1, "1 - Found"), (2, "2 - Combined/Partial"), (3, "3 - None/GRAMA")]
COLS = """city_id, city_name, county, licensing_portal_url,
          has_current_commercial, current_commercial_url, current_commercial_format,
          has_current_home, current_home_url, current_home_format,
          has_past_licenses, past_licenses_url, closures_or_new_url,
          checklist_status, missing_items_notes, last_verified_date,
          COALESCE(hand_verified, 0), COALESCE(parcel_count, 0)"""

def render_opts(cur_val):
    return "".join(f"<option value='{v}' {'selected' if v == cur_val else ''}>{lbl}</option>" for v, lbl in FLAG_OPTS)

def init_db_extras():
    conn = sqlite3.connect(DB_PATH)
    for col_sql in [
        "ALTER TABLE utah_municipal_license_sources ADD COLUMN hand_verified INTEGER DEFAULT 0",
        "ALTER TABLE utah_municipal_license_sources ADD COLUMN parcel_count INTEGER DEFAULT 0"
    ]:
        try:
            conn.execute(col_sql)
        except sqlite3.OperationalError:
            pass
    conn.execute("""
        CREATE TABLE IF NOT EXISTS activity_log (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            logged_at TEXT NOT NULL,
            city_id INTEGER,
            city_name TEXT,
            county TEXT,
            status TEXT,
            summary TEXT
        )
    """)
    if PARCEL_DB.exists():
        pconn = sqlite3.connect(PARCEL_DB)
        city_counts = pconn.execute("SELECT lower(trim(city)), COUNT(*) FROM statewide_parcels WHERE city != '' GROUP BY lower(trim(city))").fetchall()
        pconn.close()
        for cname_low, cnt in city_counts:
            clean = cname_low.replace(" city", "").strip()
            conn.execute("UPDATE utah_municipal_license_sources SET parcel_count = ? WHERE lower(city_name) IN (?, ?)", (cnt, cname_low, clean))
    conn.commit()
    conn.close()

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        qs = dict(urllib.parse.parse_qsl(parsed.query))
        view = qs.get("county", "RECENT")
        st_filter = qs.get("status", "ALL")
        ver_filter = qs.get("verified", "ALL")
        pq = qs.get("pq", "").strip()
        edit_id = qs.get("edit")
        msg = qs.get("msg", "")

        conn = sqlite3.connect(DB_PATH)
        total_cnt = conn.execute("SELECT COUNT(*) FROM utah_municipal_license_sources").fetchone()
        done_cnt = conn.execute("SELECT COUNT(*) FROM utah_municipal_license_sources WHERE COALESCE(hand_verified, 0) = 1").fetchone()
        pub_cnt = conn.execute("SELECT COUNT(*) FROM utah_municipal_license_sources WHERE checklist_status != 'GRAMA Required'").fetchone()
        counties = [r for r in conn.execute("SELECT DISTINCT county FROM utah_municipal_license_sources ORDER BY county").fetchall()]

        where, params = [], []
        if view not in ("ALL", "RECENT", "ACTIVE"):
            where.append("county = ?")
            params.append(view)
        elif view in ("RECENT", "ACTIVE"):
            where.append("checklist_status != 'Pending'")
        if st_filter != "ALL":
            where.append("checklist_status = ?")
            params.append(st_filter)
        if ver_filter == "UNVERIFIED":
            where.append("COALESCE(hand_verified, 0) = 0")
        elif ver_filter == "VERIFIED":
            where.append("COALESCE(hand_verified, 0) = 1")

        w_sql = ("WHERE " + " AND ".join(where)) if where else ""
        order_sql = "ORDER BY COALESCE((SELECT MAX(log_id) FROM activity_log a WHERE a.city_id = utah_municipal_license_sources.city_id), 0) DESC, parcel_count DESC" if view == "RECENT" else "ORDER BY parcel_count DESC, county, city_name"
        rows = conn.execute(f"SELECT {COLS} FROM utah_municipal_license_sources {w_sql} {order_sql}", params).fetchall()

        nxt_row = conn.execute("SELECT city_id FROM utah_municipal_license_sources WHERE COALESCE(hand_verified, 0) = 0 ORDER BY parcel_count DESC, county, city_name LIMIT 1").fetchone()
        next_unver = nxt_row if nxt_row else None
        edit_row = conn.execute(f"SELECT {COLS} FROM utah_municipal_license_sources WHERE city_id = ?", (edit_id,)).fetchone() if edit_id else None
        conn.close()

        parcel_hits, total_parcels = [], 0
        if PARCEL_DB.exists():
            pconn = sqlite3.connect(PARCEL_DB)
            total_parcels = pconn.execute("SELECT COUNT(*) FROM statewide_parcels").fetchone()
            if pq:
                like = f"%{pq.upper()}%"
                parcel_hits = pconn.execute("""
                    SELECT parcel_id, raw_address, city, county, zip_code, ownership_type, ROUND(shape_area, 1)
                    FROM statewide_parcels
                    WHERE norm_address LIKE ? OR parcel_id LIKE ? OR upper(city) LIKE ?
                    LIMIT 25
                """, (like, like, like)).fetchall()
            pconn.close()

        out = ["""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Utah Business & Parcel Intelligence Hub</title>
        <style>
            body { font-family: system-ui, sans-serif; background: #111827; color: #f3f4f6; margin: 20px; }
            a { color: #60a5fa; text-decoration: none; } a:hover { text-decoration: underline; }
            table { border-collapse: collapse; width: 100%; font-size: 13px; margin-top: 12px; }
            th, td { border: 1px solid #374151; padding: 8px; text-align: left; vertical-align: top; }
            th { background: #1f2937; position: sticky; top: 0; }
            tr:nth-child(even) { background: #161f30; }
            .card { background: #1f2937; padding: 14px; border-radius: 8px; margin-bottom: 14px; border: 1px solid #374151; }
            .stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-bottom: 14px; }
            .statbox { background: #1f2937; border: 1px solid #374151; padding: 12px; border-radius: 8px; }
            .statnum { font-size: 20px; font-weight: 700; color: #60a5fa; }
            input[type=text], select, textarea { width: 100%; background: #111827; color: #f9fafb; border: 1px solid #4b5563; padding: 6px; border-radius: 4px; box-sizing: border-box; }
            .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
            .btn { background: #2563eb; color: white; border: none; padding: 8px 14px; border-radius: 4px; cursor: pointer; font-weight: 600; display: inline-block; }
            .btn-green { background: #059669; } .btn-green:hover { background: #047857; }
            .badge { padding: 2px 6px; border-radius: 4px; font-size: 11px; font-weight: bold; }
            .st-Links { background: #065f46; color: #a7f3d0; } .st-In { background: #1e40af; color: #bfdbfe; }
            .st-GRAMA { background: #991b1b; color: #fecaca; } .st-Pending { background: #374151; color: #d1d5db; }
        </style></head><body>"""]

        nxt_btn = f"<a class='btn btn-green' href='/?county={urllib.parse.quote(view)}&status={st_filter}&verified={ver_filter}&edit={next_unver[0]}'>Next Largest Unverified City &rarr;</a>" if next_unver else ""
        out.append(f"<div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;'>"
                   f"<h2 style='margin:0;'>Utah Business License &amp; Parcel Hub</h2>{nxt_btn}</div>")
        if msg:
            out.append(f"<div style='background:#065f46;padding:8px 12px;border-radius:6px;margin-bottom:12px;'>{html.escape(msg)}</div>")

        out.append("<div class='stats'>"
                   f"<div class='statbox'><div class='statnum'>{int(*total_parcels):,}</div><div>Statewide Indexed Parcels</div></div>"
                   f"<div class='statbox'><div class='statnum'>{int(*pub_cnt)} / {int(*total_cnt)}</div><div>Public License Sources</div></div>"
                   f"<div class='statbox'><div class='statnum'>{int(*total_cnt) - int(*pub_cnt)}</div><div>GRAMA-Required Cities</div></div>"
                   f"<div class='statbox'><div class='statnum'>{int(*done_cnt)} / {int(*total_cnt)}</div><div>Hand-Verified Progress</div></div>"
                   "</div>")

        out.append("<div class='card'><form method='GET' style='display:flex;gap:10px;align-items:center;'>"
                   f"<input type='hidden' name='county' value='{html.escape(view)}'>"
                   f"<input type='hidden' name='status' value='{html.escape(st_filter)}'>"
                   f"<input type='hidden' name='verified' value='{html.escape(ver_filter)}'>"
                   f"<input type='text' name='pq' placeholder='Search 1.6M Utah Parcels by Street Address, Parcel ID, or City...' value='{html.escape(pq)}'>"
                   "<button class='btn' type='submit' style='white-space:nowrap;'>Search Parcels</button>"
                   + (f"<a href='/?county={urllib.parse.quote(view)}' style='white-space:nowrap;'>Clear</a>" if pq else "")
                   + "</form>")
        if pq:
            out.append(f"<div style='margin-top:8px;font-size:12px;color:#9ca3af;'>Showing up to 25 parcel matches for <b>{html.escape(pq)}</b>:</div>")
            out.append("<table><tr><th>Parcel ID</th><th>Address</th><th>City</th><th>County</th><th>ZIP</th><th>Ownership</th><th>Area</th></tr>")
            for pid, raddr, pcity, pcnty, pzip, pown, parea in parcel_hits:
                out.append(f"<tr><td>{html.escape(pid)}</td><td>{html.escape(raddr)}</td><td>{html.escape(pcity)}</td><td>{html.escape(pcnty)}</td><td>{html.escape(pzip)}</td><td>{html.escape(pown)}</td><td>{parea:,}</td></tr>")
            out.append("</table>")
        out.append("</div>")

        out.append("<form method='GET' style='margin-bottom:12px;display:flex;gap:10px;flex-wrap:wrap;align-items:center;'>")
        out.append("<select name='county' style='width:220px;' onchange='this.form.submit()'>")
        out.append(f"<option value='RECENT' {'selected' if view=='RECENT' else ''}>Recent History</option>")
        out.append(f"<option value='ALL' {'selected' if view=='ALL' else ''}>All 262 Entries (By Parcel Count)</option>")
        for (c,) in counties:
            out.append(f"<option value='{html.escape(c)}' {'selected' if c == view else ''}>{html.escape(c)} County</option>")
        out.append("</select><select name='status' style='width:180px;' onchange='this.form.submit()'>")
        for s in ["ALL"] + STATUS_OPTS:
            out.append(f"<option value='{s}' {'selected' if s == st_filter else ''}>Status: {s}</option>")
        out.append("</select><select name='verified' style='width:180px;' onchange='this.form.submit()'>")
        for vf, vlbl in [("ALL", "Audit: All"), ("UNVERIFIED", "Audit: Unverified Only"), ("VERIFIED", "Audit: Hand-Verified")]:
            out.append(f"<option value='{vf}' {'selected' if vf == ver_filter else ''}>{vlbl}</option>")
        out.append("</select></form>")

        if edit_row:
            cid, cname, cnty, portal, c_st, c_url, c_fmt, h_st, h_url, h_fmt, p_st, p_url, cl_url, st, notes, dt, hver, pcnt = edit_row
            p_btn = f"<a class='btn' style='margin-left:10px;background:#4b5563;' href='{html.escape(portal)}' target='_blank'>Open City Portal &nearr;</a>" if portal else ""
            out.append(f"<div class='card' style='border-color:#2563eb;'><h3>Auditing: {html.escape(cname)} ({html.escape(cnty)} County — {pcnt:,} parcels) {p_btn}</h3>")
            out.append("<form method='POST' action='/save'>")
            out.append(f"<input type='hidden' name='city_id' value='{cid}'><input type='hidden' name='ret_q' value='county={urllib.parse.quote(view)}&status={st_filter}&verified={ver_filter}'>")
            out.append("<div class='grid'>")
            out.append(f"<div><label>Main Portal URL</label><input type='text' name='portal' value='{html.escape(portal or '')}'></div>")
            out.append("<div><label>Checklist Status</label><select name='status'>")
            for s in STATUS_OPTS:
                out.append(f"<option value='{s}' {'selected' if s == st else ''}>{s}</option>")
            out.append("</select></div>")
            out.append(f"<div><label>Commercial License URL</label><input type='text' name='comm_url' value='{html.escape(c_url or '')}'></div>")
            out.append(f"<div><label>Commercial Status & Format</label><div style='display:flex;gap:6px;'><select name='comm_st'>{render_opts(c_st)}</select><input type='text' name='comm_fmt' placeholder='XLSX/PDF/HTML' value='{html.escape(c_fmt or '')}'></div></div>")
            out.append(f"<div><label>Home-Based License URL</label><input type='text' name='home_url' value='{html.escape(h_url or '')}'></div>")
            out.append(f"<div><label>Home-Based Status & Format</label><div style='display:flex;gap:6px;'><select name='home_st'>{render_opts(h_st)}</select><input type='text' name='home_fmt' placeholder='XLSX/PDF/HTML' value='{html.escape(h_fmt or '')}'></div></div>")
            out.append(f"<div><label>Past / Archive URL</label><input type='text' name='past_url' value='{html.escape(p_url or '')}'></div>")
            out.append(f"<div><label>Past Status & Closures URL</label><div style='display:flex;gap:6px;'><select name='past_st'>{render_opts(p_st)}</select><input type='text' name='closures_url' placeholder='Closures URL' value='{html.escape(cl_url or '')}'></div></div>")
            out.append("</div>")
            out.append(f"<div style='margin-top:10px;'><label>Where Does It Stop? / Missing Dots Notes</label><textarea name='notes' rows='2'>{html.escape(notes or '')}</textarea></div>")
            out.append(f"<div style='margin-top:10px;display:flex;gap:12px;align-items:center;'>"
                       f"<label style='cursor:pointer;'><input type='checkbox' name='hand_verified' value='1' {'checked' if hver else ''}> <b>Mark Hand-Verified</b></label>"
                       f"<button class='btn' type='submit' name='action' value='save'>Save</button>"
                       f"<button class='btn btn-green' type='submit' name='action' value='save_next'>Verify & Next Largest City &rarr;</button>"
                       f"<a href='/?county={urllib.parse.quote(view)}&status={st_filter}&verified={ver_filter}'>Close</a></div>")
            out.append("</form></div>")

        out.append(f"<div style='font-size:13px;color:#9ca3af;'>Showing {len(rows)} rows</div>")
        out.append("<table><tr><th>Audit</th><th>City</th><th>Parcels</th><th>Status</th><th>Portal</th><th>Commercial</th><th>Home-Based</th><th>Past</th><th>Notes</th></tr>")
        for r in rows:
            cid, cname, cnty, portal, c_st, c_url, c_fmt, h_st, h_url, h_fmt, p_st, p_url, cl_url, st, notes, dt, hver, pcnt = r
            cls = "st-" + st.partition(" ")[0][0]
            chk = "&#9989; " if hver else ""
            p_link = f"<a href='{html.escape(portal)}' target='_blank'>Open</a>" if portal else "-"
            c_link = f"<a href='{html.escape(c_url)}' target='_blank'>{html.escape(c_fmt or 'Link')}</a>" if c_url else f"({c_st})"
            h_link = f"<a href='{html.escape(h_url)}' target='_blank'>{html.escape(h_fmt or 'Link')}</a>" if h_url else f"({h_st})"
            pa_link = f"<a href='{html.escape(p_url)}' target='_blank'>Past</a>" if p_url else f"({p_st})"
            out.append(f"<tr><td><a class='btn' style='padding:4px 8px;font-size:12px;' href='/?county={urllib.parse.quote(view)}&status={st_filter}&verified={ver_filter}&edit={cid}'>Audit</a></td>"
                       f"<td>{chk}<b>{html.escape(cname)}</b><br><small>{html.escape(cnty)}</small></td>"
                       f"<td>{pcnt:,}</td>"
                       f"<td><span class='badge {cls}'>{html.escape(st)}</span></td>"
                       f"<td>{p_link}</td><td>{c_link}</td><td>{h_link}</td><td>{pa_link}</td>"
                       f"<td>{html.escape(notes or '')}</td></tr>")
        out.append("</table></body></html>")

        body = "".join(out).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path == "/save":
            length = int(self.headers.get("Content-Length", 0))
            data = dict(urllib.parse.parse_qsl(self.rfile.read(length).decode("utf-8")))
            cid = int(data.get("city_id", 0))
            ret_q = data.get("ret_q", "county=RECENT")
            act = data.get("action", "save")
            hver = 1 if (data.get("hand_verified") == "1" or act == "save_next") else 0

            conn = sqlite3.connect(DB_PATH)
            conn.execute("""
                UPDATE utah_municipal_license_sources
                SET licensing_portal_url = ?, has_current_commercial = ?, current_commercial_url = ?, current_commercial_format = ?,
                    has_current_home = ?, current_home_url = ?, current_home_format = ?, has_past_licenses = ?, past_licenses_url = ?,
                    closures_or_new_url = ?, checklist_status = ?, missing_items_notes = ?, last_verified_date = ?, hand_verified = ?
                WHERE city_id = ?
            """, (data.get("portal", "").strip(), int(data.get("comm_st") or 0), data.get("comm_url", "").strip(), data.get("comm_fmt", "").strip(),
                  int(data.get("home_st") or 0), data.get("home_url", "").strip(), data.get("home_fmt", "").strip(), int(data.get("past_st") or 0),
                  data.get("past_url", "").strip(), data.get("closures_url", "").strip(), data.get("status", "In Progress"),
                  data.get("notes", "").strip(), date.today().isoformat(), hver, cid))
            conn.commit()
            nxt = conn.execute("SELECT city_id FROM utah_municipal_license_sources WHERE COALESCE(hand_verified, 0) = 0 ORDER BY parcel_count DESC, county, city_name LIMIT 1").fetchone() if act == "save_next" else None
            conn.close()
            export_checklist()

            loc = f"/?{ret_q}&msg=Saved" + (f"&edit={nxt[0]}" if nxt else "")
            self.send_response(303)
            self.send_header("Location", loc)
            self.end_headers()

if __name__ == "__main__":
    init_db_extras()
    HTTPServer.allow_reuse_address = True
    print("Utah Business & Parcel Hub running at http://0.0.0 ...")
    HTTPServer(("0.0.0.0", 8095), Handler).serve_forever()
