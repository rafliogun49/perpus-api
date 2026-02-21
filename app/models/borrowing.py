from datetime import date
from sqlmodel import SQLModel, Field

class BorrowingHistory(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    book_id: int = Field(foreign_key="book.id")
    member_id: int = Field(foreign_key="member.id")
    borrowed_date: date
    returned_date: date | None = None