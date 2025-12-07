from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import date, datetime
from app.db.database import get_db
from app.models.achievement import Patent
from pydantic import BaseModel

router = APIRouter()

class PatentCreate(BaseModel):
    title: str
    patent_no: str = None
    inventors: str = None
    apply_date: date = None
    status: str = None

class PatentResponse(BaseModel):
    id: int
    title: str
    patent_no: str = None
    inventors: str = None
    apply_date: date = None
    status: str = None
    created_at: datetime = None
    
    class Config:
        from_attributes = True

@router.post("/", response_model=PatentResponse)
def create_patent(patent: PatentCreate, db: Session = Depends(get_db)):
    new_patent = Patent(**patent.dict())
    db.add(new_patent)
    db.commit()
    db.refresh(new_patent)
    return new_patent

@router.get("/", response_model=List[PatentResponse])
def list_patents(skip: int = 0, limit: int = 100, status: str = None, keyword: str = None, db: Session = Depends(get_db)):
    query = db.query(Patent)
    
    if status:
        query = query.filter(Patent.status == status)
    
    if keyword:
        query = query.filter(Patent.title.contains(keyword))
    
    patents = query.offset(skip).limit(limit).all()
    return patents

@router.get("/stats")
def get_patent_stats(db: Session = Depends(get_db)):
    from sqlalchemy import func
    total = db.query(Patent).count()
    by_status = db.query(Patent.status, func.count(Patent.id)).group_by(Patent.status).all()
    
    return {
        "total": total,
        "by_status": {status: count for status, count in by_status if status}
    }

@router.get("/{patent_id}", response_model=PatentResponse)
def get_patent(patent_id: int, db: Session = Depends(get_db)):
    patent = db.query(Patent).filter(Patent.id == patent_id).first()
    if not patent:
        raise HTTPException(status_code=404, detail="专利不存在")
    return patent

@router.put("/{patent_id}", response_model=PatentResponse)
def update_patent(patent_id: int, patent: PatentCreate, db: Session = Depends(get_db)):
    db_patent = db.query(Patent).filter(Patent.id == patent_id).first()
    if not db_patent:
        raise HTTPException(status_code=404, detail="专利不存在")
    
    for key, value in patent.dict().items():
        setattr(db_patent, key, value)
    
    db.commit()
    db.refresh(db_patent)
    return db_patent

@router.delete("/{patent_id}")
def delete_patent(patent_id: int, db: Session = Depends(get_db)):
    patent = db.query(Patent).filter(Patent.id == patent_id).first()
    if not patent:
        raise HTTPException(status_code=404, detail="专利不存在")
    
    db.delete(patent)
    db.commit()
    return {"message": "删除成功"}
