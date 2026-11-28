# County Foreclosure Tracker

> A Python automation tool that watches a county's public foreclosure listings, detects **new** properties, and delivers them to a Google Sheet and Telegram.

## Overview

Real-estate investors often check county sheriff-sale pages by hand every day. It is slow, repetitive, and a new listing is easy to miss.

This project automates that check. It reads a county's public listing page, remembers what it has already seen, and reports only what is new. If the source website changes and the scraper breaks, the owner is warned instead of getting silence.

## Screenshots

**Report (demo data). New listings are highlighted.**

![Report](screenshots/report.png)

**One run in the terminal**

![Terminal](screenshots/terminal.png)

**Google Sheet receiving new listings**

![Sheet](screenshots/sheet.png)

**Scheduled daily run on GitHub Actions**

![Actions](screenshots/actions.png)

## Features

- Scrapes a real, public county sheriff-sale page (Wood County, WI is included as a working example)
- Stores listings in SQLite and detects which ones are new since the last run
- Skips cancelled sales
- Generates an HTML report with new listings highlighted
- Sends new listings to Google Sheets, and alerts to Telegram
- Warns the owner if the scraper crashes, returns nothing unexpectedly, or the Sheets update fails
- Runs daily in the cloud with GitHub Actions (configured in a private deployment)
- Adding a new county needs one small file

## Tech stack

| Tool | Why it is used |
|------|----------------|
| Python | main language |
| requests + BeautifulSoup | fetch and parse static HTML pages |
| Playwright | template for JavaScript-heavy sites (`sources/county.py`) |
| SQLite | simple persistent storage, no server needed |
| Google Sheets API (gspread) | easy-to-share output for non-technical users |
| Telegram Bot API | instant alerts |
| GitHub Actions | free scheduled runs in the cloud |

## How it works

```mermaid
flowchart LR
    A["County sheriff-sale page"] --> B["Scraper (sources/*.py)"]
    B --> C[("SQLite database")]
    C --> D{"New listing?"}
    D -->|yes| E["HTML report"]
    D -->|yes| F["Google Sheet"]
    D -->|yes| G["Telegram alert"]
    B -.->|crash or 0 rows| H["Owner warning"]
```

1. A source file fetches the page and returns a list of listings.
2. `db.py` compares them with the database and keeps only the new ones.
3. `report.py`, `sheets.py` and `notify.py` deliver the new listings.
4. Errors are reported to the owner only.

## Project structure

```
run.py            runs one full cycle
db.py             SQLite storage and "what is new?" logic
report.py         HTML report
sheets.py         Google Sheets output
notify.py         Telegram alerts
sources/
  demo.py         fake data for testing
  wood_wi.py      real scraper: Wood County, WI (static HTML table)
  county.py       template for JavaScript-heavy sites (Playwright)
requirements.txt  Python libraries
```

## Installation

```bash
git clone https://github.com/USERNAME/county-foreclosure-tracker.git
cd county-foreclosure-tracker
pip install -r requirements.txt
```

`playwright install chromium` is only needed if you use the `county.py` template.

## Usage

**Demo (fake data, no accounts needed):**

```bash
python run.py            # first run: everything is new
python run.py            # same data: 0 new
DEMO_DAY=2 python run.py # next "day": only 3 new rows
```
On Windows PowerShell use: `$env:DEMO_DAY=2; python run.py`

Then open `report.html`.

**Real data (Wood County, WI):**

```bash
python run.py wood_wi
```
Some government sites block certain networks or countries. If the page times out, try another network.

**Optional outputs.** Set these environment variables to enable them. Missing ones are skipped.

| Name | Purpose |
|------|---------|
| `TELEGRAM_TOKEN`, `TELEGRAM_CHAT_ID` | Telegram alerts |
| `GOOGLE_CREDS_JSON`, `SHEET_ID` | Google Sheets output |

## Results

Sample run with the demo data:

```
Scraped 13, new 13.     (first run)
Scraped 13, new 0.      (same data again)
Scraped 16, new 3.      (next "day": only the new listings)
```

Sample alert:

```
3 new properties (demo):
- 6411 Cedar Ln, Demo County, FL | $74,000 | sale 2027-02-06
- 2301 Lake Dr, Demo County, FL | $73,000 | sale 2027-01-12
- 1026 Oak St, Demo County, FL | $100,000 | sale 2027-01-15
```

On real data, the Wood County source returned 7 upcoming listings. They were added to a Google Sheet and sent to Telegram, and the next run with unchanged data reported 0 new listings.

## Privacy and security

- This repository contains only code and fake demo data. No real people, clients or credentials are stored here.
- API keys and tokens are read from environment variables and are never committed.
- Screenshots hide personal details.

## Limitations

- Public data only. Check each site's terms and `robots.txt` before scraping.
- Some pages do not publish the amount owed, so it shows as "n/a".
- Websites change layout, so scrapers need maintenance. That is why the failure alert exists.
- One source per run, and one set of notification settings.

## Future improvements

- [ ] Extract amount owed and lender from notice PDFs with an LLM, and measure its accuracy
- [ ] Lead scoring
- [ ] Multi-client configuration
- [ ] Small web dashboard

## License

MIT
