from sqlmodel import SQLModel

class BookCreate(SQLModel):
    isbn: str
    name: str
    description: str

class BookResponse(SQLModel):
    id: int
    isbn: str
    name: str
    description: str