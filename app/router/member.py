from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.models.member import Member
from app.models.engine import get_session
from app.schema.member import MemberCreate, MemberResponse

router = APIRouter(prefix="/members", tags=["Members"])

@router.get("/", response_model=list[MemberResponse])
def get_members(session: Session = Depends(get_session), limit: int = 10):
    members = session.exec(select(Member).limit(limit)).all()
    return members

@router.post("/", response_model=MemberResponse)
def create_member(member: MemberCreate, session: Session = Depends(get_session)):
    db_member = Member(email = member.email, name=member.name)
    session.add(db_member)
    session.commit()
    session.refresh(db_member)
    return db_member

@router.put("/{member_id}", response_model=MemberResponse)
def update_member(member_id: int, member: MemberCreate, session: Session = Depends(get_session)):
    db_member = session.get(Member, member_id)
    if not db_member:
        raise HTTPException(status_code=404, detail="Member not found")
    db_member.email = member.email
    db_member.name = member.name
    session.commit()
    session.refresh(db_member)
    return db_member

@router.delete("/{member_id}")
def delete_member(member_id: int, session: Session = Depends(get_session)):
    db_member = session.get(Member, member_id)
    if not db_member:
        raise HTTPException(status_code=404, detail="Member not found")
    session.delete(db_member)
    session.commit()
    return {"message": "Member deleted"}