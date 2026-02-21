from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.models.book import Book
from app.models.engine import get_session
from app.schema.book import BookCreate, BookResponse

router = APIRouter(prefix="/books", tags=["Books"])

@router.get("/", response_model=list[BookResponse])
def get_books(session: Session = Depends(get_session), limit: int = 10):
    books = session.exec(select(Book).limit(limit)).all()
    return books

@router.post("/", response_model=BookResponse)
def create_book(book: BookCreate, session: Session = Depends(get_session)):
    db_book = Book(isbn=book.isbn, name=book.name, description=book.description)
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book

@router.put("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book: BookCreate, session: Session = Depends(get_session)):
    db_book = session.get(Book, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    db_book.isbn = book.isbn
    db_book.name = book.name
    db_book.description = book.description
    session.commit()
    session.refresh(db_book)
    return db_book

@router.delete("/{book_id}")
def delete_book(book_id: int, session: Session = Depends(get_session)):
    db_book = session.get(Book, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    session.delete(db_book)
    session.commit()
    return {"message": "Book deleted"}