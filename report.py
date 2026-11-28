import html

def build(conn, new_rows, path="report.html"):
    new_keys = {(r["address"], r["sale_date"]) for r in new_rows}
    rows = conn.execute("SELECT address, owner, amount, sale_date, first_seen "
                        "FROM listings ORDER BY first_seen DESC, sale_date").fetchall()
    tr = ""
    for a, o, amt, d, fs in rows:
        cls = ' class="new"' if (a, d) in new_keys else ""
        tr += f"<tr{cls}><td>{html.escape(a)}</td><td>{html.escape(o)}</td><td>{('$%s' % format(amt, ',.0f')) if amt else 'n/a'}</td><td>{d}</td><td>{fs}</td></tr>"
    page = f"""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>LeadWatch</title><style>
body{{font-family:system-ui,sans-serif;margin:24px;color:#222}}
h1{{font-size:20px}} .wrap{{overflow-x:auto}}
table{{border-collapse:collapse;width:100%;min-width:560px}}
th,td{{padding:8px 10px;border-bottom:1px solid #ddd;text-align:left;font-size:14px}}
th{{background:#f4f4f4}} tr.new{{background:#e8f7e8;font-weight:600}}
</style><h1>LeadWatch: {len(new_rows)} new today, {len(rows)} total</h1>
<p>Green rows are new since the last run.</p>
<div class=wrap><table><tr><th>Address</th><th>Owner</th><th>Amount owed</th><th>Sale date</th><th>First seen</th></tr>{tr}</table></div>"""
    open(path, "w").write(page)
