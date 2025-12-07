from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from app.db.database import get_db
from app.models.award import AwardApply
from pydantic import BaseModel

router = APIRouter()

class AwardCreate(BaseModel):
    title: str
    apply_year: int = None
    apply_unit: str = None
    status: str = None

class AwardResponse(BaseModel):
    id: int
    title: str
    apply_year: int = None
    apply_unit: str = None
    status: str = None
    created_at: datetime = None
    
    class Config:
        from_attributes = True

@router.post("/", response_model=AwardResponse)
def create_award(award: AwardCreate, db: Session = Depends(get_db)):
    new_award = AwardApply(**award.dict())
    db.add(new_award)
    db.commit()
    db.refresh(new_award)
    return new_award

@router.get("/", response_model=List[AwardResponse])
def list_awards(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    awards = db.query(AwardApply).offset(skip).limit(limit).all()
    return awards

@router.get("/{award_id}", response_model=AwardResponse)
def get_award(award_id: int, db: Session = Depends(get_db)):
    award = db.query(AwardApply).filter(AwardApply.id == award_id).first()
    if not award:
        raise HTTPException(status_code=404, detail="奖励申报不存在")
    return award

@router.put("/{award_id}", response_model=AwardResponse)
def update_award(award_id: int, award: AwardCreate, db: Session = Depends(get_db)):
    db_award = db.query(AwardApply).filter(AwardApply.id == award_id).first()
    if not db_award:
        raise HTTPException(status_code=404, detail="奖励申报不存在")
    
    for key, value in award.dict().items():
        setattr(db_award, key, value)
    
    db.commit()
    db.refresh(db_award)
    return db_award

@router.delete("/{award_id}")
def delete_award(award_id: int, db: Session = Depends(get_db)):
    award = db.query(AwardApply).filter(AwardApply.id == award_id).first()
    if not award:
        raise HTTPException(status_code=404, detail="奖励申报不存在")
    
    db.delete(award)
    db.commit()
    return {"message": "删除成功"}
