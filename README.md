# County Foreclosure Tracker

**Problem:** Real-estate investors check county foreclosure and sheriff-sale pages by hand every day. It is slow, and a new listing is easy to miss.

**Solution:** This tool checks a county's public listing page automatically every day and sends only the **new** listings to a Google Sheet, Telegram or email.

**What this project shows:** a complete, working data pipeline: web scraping, SQL storage, deduplication, API integrations, scheduled cloud runs, and failure alerts.

## What it does

1. **Scrapes** a real, public county sheriff-sale page (Wood County, Wisconsin is included as a working example)
2. **Saves** listings in a SQLite database and detects which ones are **new** since the last run
3. **Creates** a simple HTML report with new listings highlighted
4. **Sends** new listings to a Google Sheet, and alerts to Telegram and email
5. **Warns the owner** if the scraper crashes or unexpectedly returns nothing
6. **Runs every day automatically** in the cloud (GitHub Actions) in the private deployment

## Screenshots

**Report (demo data), new listings are highlighted**
![Report](screenshots/report.png)

**Terminal output of a run**
![Terminal](screenshots/terminal.png)

**Google Sheet receiving new listings (personal details hidden)**
![Sheet](screenshots/sheet.png)

**Scheduled cloud run (GitHub Actions)**
![Actions](screenshots/actions.png)

## Works on a real website

`sources/wood_wi.py` reads the public Wood County, WI sheriff-sale page. In the private deployment it runs daily on GitHub Actions and delivers the new listings to a Google Sheet and Telegram.

```bash
python run.py wood_wi
```

Some government sites block certain networks or countries. If the page times out, try another network.

## Try it yourself (no accounts needed)

```bash
pip install -r requirements.txt
python run.py            # demo data (fake): everything is "new"
python run.py            # same data again: 0 new
DEMO_DAY=2 python run.py # "tomorrow": only the 3 new rows are flagged
```

Then open `report.html`.
On Windows PowerShell use: `$env:DEMO_DAY=2; python run.py`

## Project structure

```
run.py          runs one full cycle
db.py           SQLite storage and "what is new?" logic
report.py       HTML report
sheets.py       Google Sheets output
notify.py       Telegram and email alerts
sources/
  demo.py       fake data for testing
  wood_wi.py    real scraper: Wood County, WI (static HTML table)
  county.py     template for JavaScript-heavy sites (Playwright)
requirements.txt
```

## Adding another county

Create `sources/<county>.py` with a `fetch()` function that returns a list of dicts with
`address`, `owner`, `amount` and `sale_date`. Nothing else needs to change.

## Privacy and security

- This repository contains only code and fake demo data. No real people, clients or credentials are stored here.
- API keys and tokens are read from environment variables and are never committed.
- Screenshots hide personal details.

## Configuration (environment variables, all optional)

| Name | Purpose |
|------|---------|
| `TELEGRAM_TOKEN`, `TELEGRAM_CHAT_ID` | Telegram alerts |
| `GOOGLE_CREDS_JSON`, `SHEET_ID` | Google Sheets output (service account) |
| `EMAIL_USER`, `EMAIL_APP_PASSWORD`, `EMAIL_TO`, `OWNER_EMAIL` | Email alerts |

## Limitations

- Public data only. Check each site's terms and `robots.txt` before scraping.
- Some pages do not publish the amount owed.
- Websites change layout, so scrapers need maintenance. That is why the failure alert exists.

## Roadmap

- [ ] Extract amount owed and lender from notice PDFs with an LLM, and measure accuracy
- [ ] Lead scoring
- [ ] Multi-client configuration
- [ ] Small web dashboard

## License

MIT
