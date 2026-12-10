#!/usr/bin/env python3
import os, sys, urllib.parse
import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) UtahBizLicenseScout/3.0"}
BIZ_KEYS = ("business", "licens", "directory", "archive", "documentcenter", "current", "active", "closure", "new-business", "roster")
BAD_PATHS = ("election", "disclosure", "agenda", "minute", "ordinance", "budget", "audit", "court", "police", "fire", "park", "water", "stormwater")
IGNORE_EXT = (".jpg", ".jpeg", ".png", ".gif", ".svg", ".css", ".js", ".mp4", ".mp3", ".zip")

def fetch_safe(url, timeout=15):
    try:
        r = requests.get(url, timeout=timeout, headers=HEADERS, allow_redirects=True)
        return r, None
    except Exception as e:
        return None, str(e)

def exact_host(base_url, target_url):
    b = urllib.parse.urlparse(base_url).netloc.lower().replace("www.", "")
    t = urllib.parse.urlparse(target_url).netloc.lower().replace("www.", "")
    return b == t and b != "utah.gov"

def preview_city(home_url):
    if not home_url.startswith("http"):
        home_url = "https://" + home_url.strip()
    r0, err0 = fetch_safe(home_url)
    if err0 or r0 is None or r0.status_code >= 400:
        print(f"[ERR] {home_url} -> {err0 or getattr(r0, 'status_code', '')}")
        return

    canon = r0.url
    print(f"\n=== DRY-RUN PREVIEW: {canon} ===")
    visited = {canon}
    queue = []

    for suffix in ("/BusinessDirectoryii.aspx", "/business-directory", "/business-licensing", "/business-licenses", "/departments/business-licensing"):
        pu = urllib.parse.urljoin(canon, suffix)
        if pu not in visited:
            visited.add(pu)
            queue.append((1, pu))

    soup0 = BeautifulSoup(r0.text, "html.parser")
    for a in soup0.find_all("a", href=True):
        txt = a.get_text(" ", strip=True)
        u, _, _ = urllib.parse.urljoin(canon, a["href"]).partition("#")
        if exact_host(canon, u) and not urllib.parse.urlparse(u).path.lower().endswith(IGNORE_EXT) and u not in visited:
            combo = (txt + " " + u).lower()
            if any(k in combo for k in BIZ_KEYS) and not any(b in combo for b in BAD_PATHS):
                visited.add(u)
                queue.append((1, u))

    crawled = 0
    while queue and crawled < 30:
        depth, u = queue.pop(0)
        pr, perr = fetch_safe(u, timeout=12)
        crawled += 1
        if perr or pr is None or pr.status_code >= 400:
            continue
        ps = BeautifulSoup(pr.text, "html.parser")
        bl = pr.text.lower()

        if any(k in pr.url.lower() for k in ("business-licens", "business_licens", "businesslicensing", "businesslicenses")):
            print(f"  [PORTAL] {pr.url}")

        for a in ps.find_all("a", href=True):
            full = urllib.parse.urljoin(pr.url, a["href"])
            if not exact_host(canon, full):
                continue
            lbl = a.get_text(" ", strip=True)
            combo = (lbl + " " + full).lower()
            if any(b in combo for b in BAD_PATHS):
                continue
            if any(ext in full.lower() for ext in (".xlsx", ".xls", ".csv")):
                print(f"  [SHEET]  {lbl[:45]} -> {full}")
            elif (".pdf" in full.lower() or "documentcenter/view/" in full.lower()) and any(k in combo for k in ("active", "current", "list", "new business", "monthly", "closure", "issued", "directory")):
                if not any(x in combo for x in ("application", "form", "checklist", "fee", "guide", "packet")):
                    print(f"  [PDF]    {lbl[:45]} -> {full}")

        if "businessdirectoryii.aspx" in pr.url.lower():
            print(f"  [DIR?]   {pr.url} (verify it lists businesses, not county resources)")
        if "archive.aspx?amid=" in pr.url.lower() and "business" in bl:
            print(f"  [ARCH]   {pr.url}")

        if depth < 2 and any(k in pr.url.lower() for k in ("business", "licens", "directory", "archive")):
            for sub_a in ps.find_all("a", href=True):
                stxt = sub_a.get_text(" ", strip=True)
                su, _, _ = urllib.parse.urljoin(pr.url, sub_a["href"]).partition("#")
                scombo = (stxt + " " + su).lower()
                if exact_host(canon, su) and not urllib.parse.urlparse(su).path.lower().endswith(IGNORE_EXT) and su not in visited:
                    if any(k in scombo for k in BIZ_KEYS) and not any(b in scombo for b in BAD_PATHS):
                        visited.add(su)
                        queue.append((2, su))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: license_scout.py '<Homepage URL>'")
        sys.exit(1)
    preview_city(sys.argv)
