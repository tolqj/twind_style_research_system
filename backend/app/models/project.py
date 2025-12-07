from sqlalchemy import Column, Integer, String, Date, DateTime, Text, ForeignKey, DECIMAL
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.database import Base

class Project(Base):
    __tablename__ = "project"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    category = Column(String(100))
    department_id = Column(Integer, ForeignKey('department.id'))
    leader_id = Column(Integer, ForeignKey('user.id'))
    start_date = Column(Date)
    end_date = Column(Date)
    status = Column(String(50), default='draft')
    summary = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
    
    members = relationship("ProjectMember", back_populates="project")
    funds = relationship("ProjectFund", back_populates="project")

class ProjectMember(Base):
    __tablename__ = "project_member"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey('project.id'), nullable=False)
    user_id = Column(Integer, ForeignKey('user.id'), nullable=False)
    role = Column(String(64))
    
    project = relationship("Project", back_populates="members")

class ProjectFund(Base):
    __tablename__ = "project_fund"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey('project.id'), nullable=False)
    total_amount = Column(DECIMAL(14, 2), default=0)
    currency = Column(String(16), default='CNY')
    created_at = Column(DateTime, server_default=func.now())
    
    project = relationship("Project", back_populates="funds")
