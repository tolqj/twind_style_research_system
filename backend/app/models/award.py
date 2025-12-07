from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.db.database import Base

class AwardApply(Base):
    __tablename__ = "award_apply"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255))
    apply_year = Column(Integer)
    apply_unit = Column(String(255))
    status = Column(String(64))
    created_at = Column(DateTime, server_default=func.now())
