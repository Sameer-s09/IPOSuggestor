# This script seeds the database with example IPO, GMP, and price data for development/demo.
import os
from datetime import date, timedelta, datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.app.models import ipo, ipo_gmp_timeseries, ipo_prices

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost/ipo_intelligence")
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

# Example IPO
example_ipo = ipo.IPO(
    name="Example IPO Ltd",
    sector="Technology",
    issue_price_low=100,
    issue_price_high=110,
    issue_size=500,
    open_date=date.today() - timedelta(days=5),
    close_date=date.today() - timedelta(days=2),
    listing_date=date.today() + timedelta(days=2),
    exchange="NSE",
    status="CLOSED"
)
session.add(example_ipo)
session.commit()

# Example GMP time series
for i in range(7):
    gmp = ipo_gmp_timeseries.IPOGMPTimeSeries(
        ipo_id=example_ipo.id,
        gmp_value=50 + i*2,
        source="gmp-example.com",
        captured_at=datetime.now() - timedelta(days=7-i)
    )
    session.add(gmp)
session.commit()

# Example price data (empty, as not listed yet)
session.close()
print("Seeded example IPO and GMP data.")
