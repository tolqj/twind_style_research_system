from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.db.database import get_db
from app.models.user import User
from app.core.security import get_password_hash, verify_password
from pydantic import BaseModel, EmailStr

router = APIRouter()

class UserCreate(BaseModel):
    username: str
    password: str
    full_name: str = None
    email: str = None

class UserResponse(BaseModel):
    id: int
    username: str
    full_name: str = None
    email: str = None
    is_active: bool
    department_id: int = None
    
    class Config:
        from_attributes = True

class UserProfileResponse(BaseModel):
    id: int
    username: str
    name: str = None
    email: str = None
    phone: str = None
    department: str = None
    position: str = None
    bio: str = None
    
    class Config:
        from_attributes = True

class UserProfileUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    department: Optional[str] = None
    position: Optional[str] = None
    bio: Optional[str] = None

class PasswordChange(BaseModel):
    current_password: str
    new_password: str

class NotificationSettings(BaseModel):
    email: bool = True
    system: bool = True
    project: bool = True
    review: bool = False

class DisplaySettings(BaseModel):
    page_size: int = 20
    date_format: str = "YYYY-MM-DD"
    time_format: str = "24"

@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="用户名已存在")
    
    new_user = User(
        username=user.username,
        hashed_password=get_password_hash(user.password),
        full_name=user.full_name,
        email=user.email
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/", response_model=List[UserResponse])
def list_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = db.query(User).offset(skip).limit(limit).all()
    return users

# 获取当前用户信息（简化版，实际应该从token中获取user_id）
@router.get("/me", response_model=UserProfileResponse)
def get_current_user_profile(db: Session = Depends(get_db)):
    # TODO: 从JWT token中获取user_id，这里暂时使用id=1的用户
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 获取部门名称
    department_name = user.department.name if user.department else "科研管理部"
    
    return UserProfileResponse(
        id=user.id,
        username=user.username,
        name=user.full_name or "管理员",
        email=user.email or "admin@example.com",
        phone=user.phone or "13800138000",
        department=department_name,
        position=user.position or "系统管理员",
        bio=user.bio or "负责科研项目的日常管理和系统维护工作"
    )

# 更新用户资料
@router.put("/me", response_model=UserProfileResponse)
def update_user_profile(profile: UserProfileUpdate, db: Session = Depends(get_db)):
    # TODO: 从JWT token中获取user_id
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 更新基础字段
    if profile.name is not None:
        user.full_name = profile.name
    if profile.email is not None:
        # 检查邮箱是否已被使用
        existing_user = db.query(User).filter(User.email == profile.email, User.id != user.id).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="邮箱已被使用")
        user.email = profile.email
    if profile.phone is not None:
        user.phone = profile.phone
    if profile.position is not None:
        user.position = profile.position
    if profile.bio is not None:
        user.bio = profile.bio
    
    db.commit()
    db.refresh(user)
    
    # 获取部门名称
    department_name = user.department.name if user.department else (profile.department or "科研管理部")
    
    return UserProfileResponse(
        id=user.id,
        username=user.username,
        name=user.full_name or "管理员",
        email=user.email or "admin@example.com",
        phone=user.phone or "13800138000",
        department=department_name,
        position=user.position or "系统管理员",
        bio=user.bio or "负责科研项目的日常管理和系统维护工作"
    )

# 修改密码
@router.post("/me/password")
def change_password(password_data: PasswordChange, db: Session = Depends(get_db)):
    # TODO: 从JWT token中获取user_id
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 验证当前密码
    if not verify_password(password_data.current_password, user.hashed_password):
        raise HTTPException(status_code=400, detail="当前密码错误")
    
    # 更新密码
    user.hashed_password = get_password_hash(password_data.new_password)
    db.commit()
    
    return {"message": "密码修改成功"}

# 获取用户统计信息
@router.get("/me/stats")
def get_user_stats(db: Session = Depends(get_db)):
    # TODO: 实际统计用户的项目、论文、专利数量
    return {
        "projects": 15,
        "papers": 28,
        "patents": 12
    }

# 获取通知设置
@router.get("/me/notification-settings")
def get_notification_settings(db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 如果数据库中没有设置，返回默认值
    if user.notification_settings:
        return user.notification_settings
    return {
        "email": True,
        "system": True,
        "project": True,
        "review": False
    }

# 更新通知设置
@router.put("/me/notification-settings")
def update_notification_settings(settings: NotificationSettings, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 保存通知设置到数据库
    user.notification_settings = settings.dict()
    db.commit()
    
    return {
        "message": "通知设置保存成功",
        "settings": settings.dict()
    }

# 获取显示设置
@router.get("/me/display-settings")
def get_display_settings(db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 如果数据库中没有设置，返回默认值
    if user.display_settings:
        return user.display_settings
    return {
        "page_size": 20,
        "date_format": "YYYY-MM-DD",
        "time_format": "24"
    }

# 更新显示设置
@router.put("/me/display-settings")
def update_display_settings(settings: DisplaySettings, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 保存显示设置到数据库
    user.display_settings = settings.dict()
    db.commit()
    
    return {
        "message": "显示设置保存成功",
        "settings": settings.dict()
    }
