"""TEMPLATE for a real county. Copy this file per county and fill in the TODOs.
Run: python run.py county   (after: pip install playwright && playwright install chromium)
Before scraping: read the site's terms + robots.txt. Public data only."""
import time
from playwright.sync_api import sync_playwright

URL = "https://TODO-county-sheriff-sale-page"   # TODO

def fetch():
    rows = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        for attempt in range(3):                # retry on failure
            try:
                page.goto(URL, timeout=45000)
                break
            except Exception:
                time.sleep(5)
        # TODO: right-click the table in your browser -> Inspect -> find selectors
        while True:
            for tr in page.query_selector_all("table tr")[1:]:   # TODO selector
                c = [td.inner_text().strip() for td in tr.query_selector_all("td")]
                if len(c) >= 4:
                    rows.append({"address": c[0], "owner": c[1],
                                 "amount": float(c[2].replace("$", "").replace(",", "") or 0),
                                 "sale_date": c[3]})                # TODO column order
            nxt = page.query_selector("text=Next")                  # TODO pagination
            if not nxt or not nxt.is_enabled():
                break
            nxt.click()
            time.sleep(2)                                           # be polite
        browser.close()
    return rows
