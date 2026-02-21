from sqlmodel import SQLModel
from datetime import date

class BorrowCreate(SQLModel):
    book_id: int
    member_id: int

class BorrowResponse(SQLModel):
    id: int
    book_id: int
    member_id: int
    borrowed_date: date
    returned_date: date | None