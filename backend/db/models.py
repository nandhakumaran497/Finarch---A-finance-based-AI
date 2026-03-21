# backend/db/models.py
from sqlalchemy import Column, Integer, String, Float, DateTime
from .database import Base

class Transaction(Base):
    __tablename__ = 'transactions'

    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, nullable=False)
    description = Column(String, index=True)
    amount = Column(Float, nullable=False)
