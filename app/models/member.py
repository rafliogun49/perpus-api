from sqlmodel import SQLModel, Field

class Member(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    email: str
    name: str