from sqlalchemy.orm import Session
from app.models.ipo import IPO, IPOStatusEnum
from datetime import datetime

def fetch_nse_ipos():
    # Use Playwright to bypass bot protection and fetch the API JSON
    from playwright.sync_api import sync_playwright
    IPO_API_URL = "https://www.nseindia.com/api/all-upcoming-issues-ipo"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://www.nseindia.com/market-data/all-upcoming-issues-ipo", timeout=30000)
        # Wait for the page to load and cookies to be set
        page.wait_for_timeout(2000)
        # Fetch the API using the browser context (with cookies/headers)
        response = page.request.get(IPO_API_URL)
        if response.status != 200:
            raise Exception(f"NSE API returned status {response.status}")
        data = response.json()
        browser.close()
        return data.get("data", [])

def upsert_ipos_from_nse(db: Session):
    ipo_list = fetch_nse_ipos()
    for ipo in ipo_list:
        name = ipo.get("issuerName")
        open_date = ipo.get("openDate")
        close_date = ipo.get("closeDate")
        issue_price = ipo.get("priceBand")
        issue_size = ipo.get("issueSize")
        exchange = ipo.get("exchange")
        status = ipo.get("status") or IPOStatusEnum.UPCOMING
        # Parse dates and price
        try:
            open_date = datetime.strptime(open_date, "%d-%b-%Y").date() if open_date else None
        except Exception:
            open_date = None
        try:
            close_date = datetime.strptime(close_date, "%d-%b-%Y").date() if close_date else None
        except Exception:
            close_date = None
        issue_price_low, issue_price_high = None, None
        if issue_price and "-" in issue_price:
            try:
                low, high = issue_price.split("-")
                issue_price_low = float(low.strip())
                issue_price_high = float(high.strip())
            except Exception:
                pass
        elif issue_price:
            try:
                issue_price_low = issue_price_high = float(issue_price.strip())
            except Exception:
                pass
        # Upsert IPO
        db_ipo = db.query(IPO).filter(IPO.name == name).first()
        if db_ipo:
            db_ipo.open_date = open_date
            db_ipo.close_date = close_date
            db_ipo.issue_price_low = issue_price_low
            db_ipo.issue_price_high = issue_price_high
            db_ipo.issue_size = float(issue_size.replace(",", "")) if issue_size else None
            db_ipo.exchange = exchange
            db_ipo.status = status
        else:
            db_ipo = IPO(
                name=name,
                open_date=open_date,
                close_date=close_date,
                issue_price_low=issue_price_low,
                issue_price_high=issue_price_high,
                issue_size=float(issue_size.replace(",", "")) if issue_size else None,
                exchange=exchange,
                status=status
            )
            db.add(db_ipo)
    db.commit()
