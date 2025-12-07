from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from datetime import date, datetime
from app.db.database import get_db
from app.models.achievement import Paper
from pydantic import BaseModel

router = APIRouter()

class PaperCreate(BaseModel):
    title: str
    journal: str = None
    publish_date: date = None
    doi: str = None
    abstract: str = None

class PaperResponse(BaseModel):
    id: int
    title: str
    journal: str = None
    publish_date: date = None
    doi: str = None
    created_at: datetime = None
    
    class Config:
        from_attributes = True

@router.post("/", response_model=PaperResponse)
def create_paper(paper: PaperCreate, db: Session = Depends(get_db)):
    new_paper = Paper(**paper.dict())
    db.add(new_paper)
    db.commit()
    db.refresh(new_paper)
    return new_paper

@router.get("/", response_model=List[PaperResponse])
def list_papers(skip: int = 0, limit: int = 100, keyword: str = None, db: Session = Depends(get_db)):
    query = db.query(Paper)
    
    if keyword:
        query = query.filter(Paper.title.contains(keyword))
    
    papers = query.offset(skip).limit(limit).all()
    return papers

@router.get("/stats")
def get_paper_stats(db: Session = Depends(get_db)):
    from sqlalchemy import func, extract
    total = db.query(Paper).count()
    by_year = db.query(
        extract('year', Paper.publish_date).label('year'),
        func.count(Paper.id)
    ).group_by('year').all()
    
    return {
        "total": total,
        "by_year": {int(year): count for year, count in by_year if year}
    }
