from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from app.db.database import get_db
from app.models.achievement import SoftwareCopyright
from pydantic import BaseModel

router = APIRouter()

class SoftwareCreate(BaseModel):
    name: str
    reg_no: str = None
    author: str = None

class SoftwareResponse(BaseModel):
    id: int
    name: str
    reg_no: str = None
    author: str = None
    created_at: datetime = None
    
    class Config:
        from_attributes = True

@router.post("/", response_model=SoftwareResponse)
def create_software(software: SoftwareCreate, db: Session = Depends(get_db)):
    new_software = SoftwareCopyright(**software.dict())
    db.add(new_software)
    db.commit()
    db.refresh(new_software)
    return new_software

@router.get("/", response_model=List[SoftwareResponse])
def list_softwares(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    softwares = db.query(SoftwareCopyright).offset(skip).limit(limit).all()
    return softwares

@router.get("/{software_id}", response_model=SoftwareResponse)
def get_software(software_id: int, db: Session = Depends(get_db)):
    software = db.query(SoftwareCopyright).filter(SoftwareCopyright.id == software_id).first()
    if not software:
        raise HTTPException(status_code=404, detail="软件著作权不存在")
    return software

@router.put("/{software_id}", response_model=SoftwareResponse)
def update_software(software_id: int, software: SoftwareCreate, db: Session = Depends(get_db)):
    db_software = db.query(SoftwareCopyright).filter(SoftwareCopyright.id == software_id).first()
    if not db_software:
        raise HTTPException(status_code=404, detail="软件著作权不存在")
    
    for key, value in software.dict().items():
        setattr(db_software, key, value)
    
    db.commit()
    db.refresh(db_software)
    return db_software

@router.delete("/{software_id}")
def delete_software(software_id: int, db: Session = Depends(get_db)):
    software = db.query(SoftwareCopyright).filter(SoftwareCopyright.id == software_id).first()
    if not software:
        raise HTTPException(status_code=404, detail="软件著作权不存在")
    
    db.delete(software)
    db.commit()
    return {"message": "删除成功"}
