from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from datetime import date, datetime
from app.db.database import get_db
from app.models.project import Project
from pydantic import BaseModel

router = APIRouter()

class ProjectCreate(BaseModel):
    title: str
    category: str = None
    summary: str = None
    start_date: date = None
    end_date: date = None

class ProjectResponse(BaseModel):
    id: int
    title: str
    category: str = None
    status: str
    start_date: date = None
    end_date: date = None
    created_at: datetime = None
    
    class Config:
        from_attributes = True

@router.post("/", response_model=ProjectResponse)
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    new_project = Project(**project.dict())
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    return new_project

@router.get("/", response_model=List[ProjectResponse])
def list_projects(skip: int = 0, limit: int = 100, status: str = None, keyword: str = None, db: Session = Depends(get_db)):
    query = db.query(Project)
    
    if status:
        query = query.filter(Project.status == status)
    
    if keyword:
        query = query.filter(Project.title.contains(keyword))
    
    projects = query.offset(skip).limit(limit).all()
    return projects

@router.get("/stats")
def get_project_stats(db: Session = Depends(get_db)):
    total = db.query(Project).count()
    by_status = db.query(Project.status, func.count(Project.id)).group_by(Project.status).all()
    
    return {
        "total": total,
        "by_status": {status: count for status, count in by_status}
    }

@router.get("/{project_id}", response_model=ProjectResponse)
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    return project
