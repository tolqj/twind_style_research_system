from app.db.database import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

db = SessionLocal()

admin = User(
    username="admin",
    full_name="系统管理员",
    email="admin@example.com",
    hashed_password=get_password_hash("admin123"),
    is_active=True
)

db.add(admin)
db.commit()
print("管理员账号创建成功: admin / admin123")
db.close()
