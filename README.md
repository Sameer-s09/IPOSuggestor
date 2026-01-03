# IPO Intelligence Platform (India)

## Overview
A production-grade web application for tracking Indian IPOs, scraping daily Grey Market Premium (GMP) data, tracking IPO lifecycle, and providing probabilistic intelligence on IPO performance using classical ML.

## Features
- **IPO Discovery Engine**: Fetches open, upcoming, and recently closed IPOs from NSE, BSE, and aggregators.
- **GMP Web Intelligence**: Scrapes and normalizes GMP data, computes trends and volatility.
- **IPO Lifecycle Tracker**: Tracks IPOs from announcement to post-listing, including price and subscription data.
- **Historical IPO Database**: 1-year dataset with GMP, price, and returns, queryable and chartable.
- **ML Intelligence**: Predicts listing and week-1 performance using engineered features and classical ML.
- **Frontend**: TradingView-like dark UI, charts, model signals, and insights.
- **Automation**: Daily and weekly cron jobs for data ingestion, feature computation, and model retraining.

## Architecture
- **Backend**: FastAPI, SQLAlchemy, Alembic, PostgreSQL, Celery, scikit-learn
- **Frontend**: Next.js, TypeScript, Tailwind CSS, recharts
- **Automation**: Docker, docker-compose, scripts

## Database Schema
See `/backend/app/models/` for all tables. Key tables: `ipos`, `ipo_gmp_timeseries`, `ipo_prices`, `ipo_subscriptions`, `ipo_features_snapshot`, `ipo_predictions`.

## How Predictions Work
- Features: GMP slope, volatility, subscription skew, issue size, sector, market trend, etc.
- Models: Logistic Regression, Random Forest (scikit-learn)
- Output: Probability scores for positive listing and week-1 performance
- Retraining: Weekly, with feature importance tracked

## Extending Data Sources
- Add new scrapers in `/backend/app/services/`
- Register new sources in ingestion pipeline
- Update normalization logic in models/services

## Running Locally
1. Copy `.env.example` to `.env` in both backend and frontend.
2. Run `docker-compose up --build` from the `docker/` directory.
3. Run Alembic migrations for backend DB.
4. Seed example data: `python scripts/seed_example_data.py`
5. Access frontend at `http://localhost:3000` and backend at `http://localhost:8000`

## Disclaimers
- This is not investment advice.
- Probabilities are experimental.
- For educational purposes only.

---
MVP optimized for credibility, transparency, and explainability.
