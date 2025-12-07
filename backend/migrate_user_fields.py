from sqlalchemy import create_engine, text
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL)

try:
    with engine.connect() as conn:
        # 添加新字段
        try:
            conn.execute(text('ALTER TABLE user ADD COLUMN phone VARCHAR(20)'))
            print('✓ 添加 phone 字段')
        except Exception as e:
            print(f'phone 字段已存在或添加失败: {e}')
        
        try:
            conn.execute(text('ALTER TABLE user ADD COLUMN position VARCHAR(128)'))
            print('✓ 添加 position 字段')
        except Exception as e:
            print(f'position 字段已存在或添加失败: {e}')
        
        try:
            conn.execute(text('ALTER TABLE user ADD COLUMN bio TEXT'))
            print('✓ 添加 bio 字段')
        except Exception as e:
            print(f'bio 字段已存在或添加失败: {e}')
        
        try:
            conn.execute(text('ALTER TABLE user ADD COLUMN notification_settings JSON'))
            print('✓ 添加 notification_settings 字段')
        except Exception as e:
            print(f'notification_settings 字段已存在或添加失败: {e}')
        
        try:
            conn.execute(text('ALTER TABLE user ADD COLUMN display_settings JSON'))
            print('✓ 添加 display_settings 字段')
        except Exception as e:
            print(f'display_settings 字段已存在或添加失败: {e}')
        
        conn.commit()
        print('\n✅ 数据库迁移完成！')
        
except Exception as e:
    print(f'\n❌ 迁移失败: {e}')
