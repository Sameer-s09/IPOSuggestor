
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import SessionLocal
from app.models.ipo import IPO, IPOStatusEnum
from app.services.nse_ipo_scraper import upsert_ipos_from_nse

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Endpoint to trigger NSE IPO scraping
@router.post("/ipos/scrape/nse", tags=["scraper"])
def scrape_nse_ipos(db: Session = Depends(get_db)):
    upsert_ipos_from_nse(db)
    return {"message": "NSE IPOs scraped and database updated."}

@router.get("/ipos/active", response_model=List[dict])
def get_active_ipos(db: Session = Depends(get_db)):
    ipos = db.query(IPO).filter(IPO.status.in_([IPOStatusEnum.UPCOMING, IPOStatusEnum.OPEN])).all()
    return [
        {
            "id": ipo.id,
            "name": ipo.name,
            "sector": ipo.sector,
            "issue_price_low": ipo.issue_price_low,
            "issue_price_high": ipo.issue_price_high,
            "issue_size": ipo.issue_size,
            "open_date": ipo.open_date,
            "close_date": ipo.close_date,
            "listing_date": ipo.listing_date,
            "exchange": ipo.exchange,
            "status": ipo.status,
        }
        for ipo in ipos
    ]
