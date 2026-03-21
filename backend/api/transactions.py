# backend/api/transactions.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import database, models
from ..services.transaction_service import get_all_transactions, create_transaction, get_transaction_by_id
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()

class TransactionCreate(BaseModel):
    date: datetime
    description: str
    amount: float

class TransactionRead(BaseModel):
    id: int
    date: datetime
    description: str
    amount: float
    class Config:
        orm_mode = True

@router.get("/", response_model=list[TransactionRead])
def list_transactions(db: Session = Depends(database.get_db)):
    return get_all_transactions(db)

@router.get("/{transaction_id}", response_model=TransactionRead)
def read_transaction(transaction_id: int, db: Session = Depends(database.get_db)):
    transaction = get_transaction_by_id(db, transaction_id)
    if transaction is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction

@router.post("/", response_model=TransactionRead)
def create_new_transaction(transaction: TransactionCreate, db: Session = Depends(database.get_db)):
    return create_transaction(db, transaction)

