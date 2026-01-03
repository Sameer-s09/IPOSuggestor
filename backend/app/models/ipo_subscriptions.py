
from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

class IPOSubscription(Base):
    __tablename__ = "ipo_subscriptions"
    id = Column(Integer, primary_key=True, index=True)
    ipo_id = Column(Integer, ForeignKey("ipos.id"), nullable=False)
    retail_sub = Column(Float)
    qib_sub = Column(Float)
    nii_sub = Column(Float)
    total_sub = Column(Float)
    ipo = relationship("IPO", backref="subscriptions")
