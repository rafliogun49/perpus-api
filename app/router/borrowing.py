from datetime import date
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.models.borrowing import BorrowingHistory
from app.models.engine import get_session
from app.schema.borrowing import BorrowCreate, BorrowResponse

router = APIRouter(prefix="/borrowings", tags=["Borrowings"])

@router.post("/", response_model=BorrowResponse)
def borrow_book(borrow: BorrowCreate, session: Session = Depends(get_session)):
    db_borrow = BorrowingHistory(book_id=borrow.book_id, member_id=borrow.member_id, borrowed_date=date.today())
    session.add(db_borrow)
    session.commit()
    session.refresh(db_borrow)
    return db_borrow

@router.post("/{borrowing_id}/return", response_model=BorrowResponse)
def return_book(borrowing_id: int, session: Session = Depends(get_session)):
    db_borrow = session.get(BorrowingHistory, borrowing_id)
    if not db_borrow:
        raise HTTPException(status_code=404, detail="Borrowing data not valid")
    db_borrow.returned_date = date.today()
    session.commit()
    session.refresh(db_borrow)
    return db_borrow