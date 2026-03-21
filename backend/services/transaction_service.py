# backend/services/transaction_service.py
from sqlalchemy.orm import Session
from ..db import models

def get_all_transactions(db: Session):
    return db.query(models.Transaction).all()

def get_transaction_by_id(db: Session, transaction_id: int):
    return db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()

def create_transaction(db: Session, transaction_data):
    new_tx = models.Transaction(
        date=transaction_data.date,
        description=transaction_data.description,
        amount=transaction_data.amount,
    )
    db.add(new_tx)
    db.commit()
    db.refresh(new_tx)
    return new_tx
