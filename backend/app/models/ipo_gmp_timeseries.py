
from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

class IPOGMPTimeSeries(Base):
    __tablename__ = "ipo_gmp_timeseries"
    id = Column(Integer, primary_key=True, index=True)
    ipo_id = Column(Integer, ForeignKey("ipos.id"), nullable=False)
    gmp_value = Column(Float, nullable=False)
    source = Column(String)
    captured_at = Column(DateTime, nullable=False)
    ipo = relationship("IPO", backref="gmp_timeseries")
