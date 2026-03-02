import json
import re
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# ---------------- CONFIG ----------------
BASE = "https://www.banfield.com"
START_URL = "https://www.banfield.com/locations/hospitals-by-state"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
}

session = requests.Session()
session.headers.update(HEADERS)

# ---------------- HELPERS ----------------
def get_soup(url):
    r = session.get(url, timeout=30)
    r.raise_for_status()
    return BeautifulSoup(r.text, "lxml")

def extract_lat_lng_from_json(soup):
    scripts = soup.find_all("script", type="application/ld+json")

    for s in scripts:
        try:
            raw = s.get_text()
            raw = re.sub(r'[\r\n\t]+', ' ', raw)

            data = json.loads(raw) 

            if "geo" in data:
                geo = data["geo"]
                return geo.get("latitude"), geo.get("longitude")

        except Exception:
            continue

    return None, None

def scrape_details():
    soup = get_soup(START_URL)
    data = []

    for item in soup.select(".state-hospital-list-item"):

        link_tag = item.select_one(".state-hospital-name a")
        name = link_tag.get_text(strip=True) if link_tag else None
        url = urljoin(BASE, link_tag.get("href")) if link_tag else None

        address = item.select_one(".state-hospital-address div")
        address = address.get_text(strip=True) if address else None

        phone_tag = item.select_one(".state-hospital-phone a[href^='tel']")
        phone = phone_tag["href"].replace("tel:", "") if phone_tag else None

        detail_soup = get_soup(url)
        lat, lng = extract_lat_lng_from_json(detail_soup)

        data.append({
            "hospital url": url,
            'hospital name': name,
            "hospital address": address,
            "phone": phone,
            "latitude": lat,
            "longitude": lng
        })
    return data

# ---------------- RUN ----------------
if __name__ == "__main__":
    results = scrape_details()

    print(f"Total hospitals: {len(results)}")

    df = pd.DataFrame(results)
    df.to_excel("banfield_hospitals.xlsx", index=False)

    print("Excel file saved: banfield_hospitals.xlsx")
