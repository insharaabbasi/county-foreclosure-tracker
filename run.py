import sys, importlib, traceback, db, report, notify, sheets

source = sys.argv[1] if len(sys.argv) > 1 else "demo"
conn = db.connect()

# 1) Scraper crashed -> tell the owner, and make the GitHub run turn red
try:
    rows = importlib.import_module(f"sources.{source}").fetch()
except Exception as e:
    traceback.print_exc()
    notify.send(f"⚠️ LeadWatch FAILED ({source}): {type(e).__name__}. "
                f"The site may be down or changed. Check GitHub Actions logs.")
    sys.exit(1)

# 2) Zero rows although we had data before -> probably the site layout changed
before = conn.execute("SELECT COUNT(*) FROM listings WHERE source=?", (source,)).fetchone()[0]
if len(rows) == 0 and before > 0:
    notify.send(f"⚠️ LeadWatch ({source}): scraped 0 rows but we had {before} before. "
                f"Either there are no sales right now, or the site changed. Please check.")

new = db.save_new(conn, rows, source)
report.build(conn, new)

# 3) Sheets problems should not be silent either
if sheets.append(new, source) is False:
    notify.send(f"⚠️ LeadWatch ({source}): Google Sheets update failed. Telegram alerts still work.")

if new:
    top = "\n".join(
        f"- {r['address']} | {('$' + format(r['amount'], ',.0f')) if r['amount'] else 'amount n/a'} | sale {r['sale_date']}"
        for r in new[:10]
    )
    notify.send(f"{len(new)} new properties ({source}):\n{top}")
else:
    notify.send(f"No new properties today ({source}).")
print(f"Scraped {len(rows)}, new {len(new)}. Open report.html")
