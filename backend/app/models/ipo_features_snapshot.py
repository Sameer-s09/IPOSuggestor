
from sqlalchemy import Column, Integer, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

class IPOFeaturesSnapshot(Base):
    __tablename__ = "ipo_features_snapshot"
    id = Column(Integer, primary_key=True, index=True)
    ipo_id = Column(Integer, ForeignKey("ipos.id"), nullable=False)
    date = Column(Date, nullable=False)
    gmp_slope = Column(Float)
    gmp_volatility = Column(Float)
    subscription_strength = Column(Float)
    issue_size_bucket = Column(Integer)
    market_sentiment_score = Column(Float)
    ipo = relationship("IPO", backref="features_snapshots")
