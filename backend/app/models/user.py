from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Table, Text, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.database import Base

user_role = Table('user_role', Base.metadata,
    Column('user_id', Integer, ForeignKey('user.id')),
    Column('role_id', Integer, ForeignKey('role.id'))
)

role_permission = Table('role_permission', Base.metadata,
    Column('role_id', Integer, ForeignKey('role.id')),
    Column('permission_id', Integer, ForeignKey('permission.id'))
)

class Department(Base):
    __tablename__ = "department"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(128), unique=True, nullable=False)
    code = Column(String(64))
    created_at = Column(DateTime, server_default=func.now())
    
    users = relationship("User", back_populates="department")

class Role(Base):
    __tablename__ = "role"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(64), unique=True, nullable=False)
    description = Column(String(255))
    
    users = relationship("User", secondary=user_role, back_populates="roles")
    permissions = relationship("Permission", secondary=role_permission, back_populates="roles")

class Permission(Base):
    __tablename__ = "permission"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(128), nullable=False)
    code = Column(String(128), unique=True, nullable=False)
    description = Column(String(255))
    
    roles = relationship("Role", secondary=role_permission, back_populates="permissions")

class User(Base):
    __tablename__ = "user"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(128), unique=True, nullable=False, index=True)
    full_name = Column(String(128))
    email = Column(String(255), unique=True)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    department_id = Column(Integer, ForeignKey('department.id'))
    created_at = Column(DateTime, server_default=func.now())
    
    # 个人资料字段
    phone = Column(String(20))
    position = Column(String(128))
    bio = Column(Text)
    
    # 设置字段（使用JSON存储）
    notification_settings = Column(JSON, default={
        "email": True,
        "system": True,
        "project": True,
        "review": False
    })
    display_settings = Column(JSON, default={
        "page_size": 20,
        "date_format": "YYYY-MM-DD",
        "time_format": "24"
    })
    
    department = relationship("Department", back_populates="users")
    roles = relationship("Role", secondary=user_role, back_populates="users")
