
from sqlalchemy import Column, Integer, String, Float, Date, Enum
from .base import Base

class IPOStatusEnum(str, Enum):
    UPCOMING = "UPCOMING"
    OPEN = "OPEN"
    CLOSED = "CLOSED"
    LISTED = "LISTED"
    ARCHIVED = "ARCHIVED"

class IPO(Base):
    __tablename__ = "ipos"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    sector = Column(String)
    issue_price_low = Column(Float)
    issue_price_high = Column(Float)
    issue_size = Column(Float)
    open_date = Column(Date)
    close_date = Column(Date)
    listing_date = Column(Date)
    exchange = Column(String)
    status = Column(String, default=IPOStatusEnum.UPCOMING)
