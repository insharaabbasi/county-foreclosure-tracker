import os, re, json, datetime

HEADER = ["Date found", "Address", "Owner", "Amount owed", "Sale date", "Source"]

def append(new_rows, source):
    """Append new listings to a Google Sheet. Skips quietly if not configured."""
    print("sheets.py v3")
    creds = (os.getenv("GOOGLE_CREDS_JSON") or "").strip()
    sheet_id = (os.getenv("SHEET_ID") or "").strip().strip('"').strip("'")
    m = re.search(r"/d/([A-Za-z0-9_-]+)", sheet_id)   # allow a full link
    if m:
        sheet_id = m.group(1)
    if not creds or not sheet_id:
        print("Google Sheets not configured, skipping")
        return
    if not new_rows:
        print("Sheets: nothing new to add")
        return
    try:
        info = json.loads(creds)
        print("Sheets check: bot =", info.get("client_email"),
              "| project =", info.get("project_id"),
              "| sheet id length =", len(sheet_id),
              "| starts/ends =", sheet_id[:4] + "..." + sheet_id[-4:])
        import gspread
        gc = gspread.service_account_from_dict(info)
        ws = gc.open_by_key(sheet_id).sheet1
        if not ws.row_values(1):
            ws.append_row(HEADER)
        today = datetime.date.today().isoformat()
        rows = [[today, r["address"], r["owner"], r["amount"] or "", r["sale_date"], source]
                for r in new_rows]
        ws.append_rows(rows, value_input_option="USER_ENTERED")
        print(f"Sheets: added {len(rows)} rows")
        return True
    except Exception as e:
        resp = getattr(e, "response", None)
        status = getattr(resp, "status_code", "?")
        title = re.search(r"<title>(.*?)</title>", getattr(resp, "text", "") or "", re.S)
        print("Sheets FAILED:", type(e).__name__, "| http status:", status,
              "| page title:", (title.group(1).strip() if title else "none"),
              "| msg:", re.sub(r"<[^>]+>", " ", str(e))[:150])
        return False
