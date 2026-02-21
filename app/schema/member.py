from sqlmodel import SQLModel

class MemberCreate(SQLModel):
    email: str
    name: str

class MemberResponse(SQLModel):
    id: int
    email: str
    name: str
