"""Wood County, Wisconsin sheriff sales (public HTML table, no login).
Run: python run.py wood_wi
Public data only. Be polite: this runs once a day."""
import requests
from bs4 import BeautifulSoup

URL = "https://woodcountywi.gov/Departments/Sheriff/SheriffSales.aspx"
HEADERS = {"User-Agent": "Mozilla/5.0 (LeadWatch research script)"}

def parse(html):
    soup = BeautifulSoup(html, "html.parser")
    rows = []
    for tr in soup.find_all("tr"):
        tds = tr.find_all("td")
        if len(tds) < 4:
            continue  # header row or unrelated table
        date = tds[0].get_text("\n", strip=True).split("\n")[0]   # "12/2/2026"
        address = tds[1].get_text(" ", strip=True)
        parties = tds[2].get_text("\n", strip=True).split("\n")  # plaintiff v. / defendant
        status = tds[3].get_text(strip=True)
        if status.lower() == "cancelled" or not address:
            continue
        rows.append({
            "address": address,
            "owner": parties[-1].strip(" ,"),      # defendant = current owner
            "amount": None,                        # not published on this page
            "sale_date": date,
        })
    return rows

def fetch():
    r = requests.get(URL, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return parse(r.text)
