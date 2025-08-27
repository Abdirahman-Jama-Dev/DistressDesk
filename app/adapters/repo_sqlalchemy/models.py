from sqlalchemy import Column, Integer, String, Float, Date
from app.infra.db import Base

class LeadORM(Base):
    __tablename__ = "leads"
    id = Column(Integer, primary_key=True)
    source = Column(String, index=True, nullable=False)
    county = Column(String, index=True)
    address = Column(String, index=True)
    city = Column(String)
    state = Column(String, index=True)
    zip = Column(String, index=True)
    owner_name = Column(String)
    apn = Column(String, index=True)
    balance_owed = Column(Float)
    case_number = Column(String)
    filing_date = Column(Date)
    status = Column(String)
    motivation_score = Column(Float, index=True)
