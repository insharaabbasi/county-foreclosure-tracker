"""DEMO DATA ONLY (fake). Lets you test the whole pipeline offline.
Set DEMO_DAY=2 to simulate tomorrow's list (some old, some new rows)."""
import os, random, datetime

STREETS = ["Oak St", "Maple Ave", "Pine Rd", "Cedar Ln", "Lake Dr", "Elm Ct"]
NAMES = ["J. Smith", "R. Patel", "M. Garcia", "T. Brown", "L. Nguyen", "A. Khan"]

def fetch():
    day = int(os.getenv("DEMO_DAY", "1"))
    rows = []
    for i in range(10 + day * 3):
        rnd = random.Random(i)  # same row i always identical -> dedupe works
        rows.append({
            "address": f"{rnd.randint(100, 9999)} {rnd.choice(STREETS)}, Demo County, FL",
            "owner": rnd.choice(NAMES),
            "amount": rnd.randint(8, 240) * 1000,
            "sale_date": (datetime.date(2027, 1, 5) + datetime.timedelta(days=rnd.randint(0, 40))).isoformat(),
        })
    return rows
