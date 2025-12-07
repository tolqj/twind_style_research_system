from sqlalchemy import Column, Integer, String, Date, DateTime, Text, ForeignKey
from sqlalchemy.sql import func
from app.db.database import Base

class Paper(Base):
    __tablename__ = "paper"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(512), nullable=False)
    journal = Column(String(255))
    publish_date = Column(Date)
    doi = Column(String(128))
    corresponding_author_id = Column(Integer, ForeignKey('user.id'))
    abstract = Column(Text)
    created_at = Column(DateTime, server_default=func.now())

class Patent(Base):
    __tablename__ = "patent"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(512), nullable=False)
    patent_no = Column(String(128))
    inventors = Column(Text)
    apply_date = Column(Date)
    status = Column(String(128))
    created_at = Column(DateTime, server_default=func.now())

class SoftwareCopyright(Base):
    __tablename__ = "software_copyright"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255))
    reg_no = Column(String(128))
    author = Column(String(255))
    created_at = Column(DateTime, server_default=func.now())
