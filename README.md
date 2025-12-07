# 科研管理系统

Vue 3 + FastAPI + MySQL 前后端分离项目

## 快速启动

### 1. 初始化数据库
```bash
mysql -u root -proot < init_db.sql
```

### 2. 启动后端
```bash
cd backend
pip install -r requirements.txt
python main.py
```
后端运行在: http://localhost:8000

### 3. 启动前端
```bash
cd frontend
npm run dev
```
前端运行在: http://localhost:5173

## 功能模块

- 用户管理
- 项目管理
- 论文管理
- 专利管理
- 奖励申报

## 默认账号
用户名: admin
密码: admin123

（需先通过 API 创建）
