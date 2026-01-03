
from sqlalchemy import Column, Integer, Float, Date, ForeignKey, String
from sqlalchemy.orm import relationship
from .base import Base

class IPOPrediction(Base):
    __tablename__ = "ipo_predictions"
    id = Column(Integer, primary_key=True, index=True)
    ipo_id = Column(Integer, ForeignKey("ipos.id"), nullable=False)
    prediction_date = Column(Date, nullable=False)
    prob_positive_listing = Column(Float)
    prob_positive_week1 = Column(Float)
    confidence_score = Column(Float)
    model_version = Column(String)
    ipo = relationship("IPO", backref="predictions")
