# 矿山科研管理系统部署文档

## 一、准备环境

### 1.1 系统要求
- 操作系统: Windows / Linux / macOS
- Python: 3.8+
- Node.js: 16+
- MySQL: 5.7+ / 8.0+

### 1.2 安装 Python 依赖
进入后端目录并安装依赖：
```bash
cd backend
pip install -r requirements.txt
```

依赖包含：
- fastapi - Web框架
- uvicorn - ASGI服务器
- sqlalchemy - ORM框架
- pymysql - MySQL驱动
- python-jose - JWT认证
- passlib - 密码加密
- python-multipart - 文件上传
- pydantic / pydantic-settings - 数据验证
- python-dotenv - 环境变量管理

### 1.3 安装前端依赖
进入前端目录并安装依赖：
```bash
cd frontend
npm install
```

依赖包含：
- Vue 3 - 前端框架
- Vue Router - 路由管理
- Element Plus - UI组件库
- Axios - HTTP客户端
- ECharts - 数据可视化
- Tailwind CSS - CSS框架
- TypeScript - 类型系统

### 1.4 配置环境变量
编辑 `backend/.env` 文件，配置数据库连接和系统参数：
```env
DATABASE_URL=mysql+pymysql://root:root@localhost:3306/research_db
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**重要提示**：
- 根据实际情况修改数据库用户名、密码和主机地址
- 生产环境必须修改 `SECRET_KEY` 为随机复杂字符串

---

## 二、准备数据库

### 2.1 创建数据库
确保 MySQL 服务已启动，然后执行：
```bash
mysql -u root -p
```

输入密码后，在 MySQL 命令行执行：
```sql
CREATE DATABASE IF NOT EXISTS research_db CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci;
exit;
```

### 2.2 初始化数据库结构
在项目根目录执行：
```bash
mysql -u root -proot < init_db.sql
```

**注意**: `-proot` 中 `-p` 和密码之间没有空格

数据库结构包含：
- 部门管理 (department)
- 角色权限 (role, permission, role_permission)
- 用户管理 (user, user_role)
- 项目管理 (project, project_member, project_fund 等)
- 成果管理 (paper, patent, software_copyright)
- 奖励申报 (award_apply, award_review)
- 日志记录 (login_log, operation_log)

### 2.3 创建管理员账号
进入后端目录，执行初始化脚本：
```bash
cd backend
python init_admin.py
```

默认管理员账号：
- 用户名: `admin`
- 密码: `admin123`

---

## 三、插入测试数据

### 3.1 执行测试数据脚本
在 backend 目录下执行：
```bash
python insert_test_data.py
```

### 3.2 测试数据说明
脚本会自动插入以下测试数据：

**部门数据** (4个):
- 计算机科学与技术学院 (CS)
- 资源与环境工程学院 (RE)
- 地质工程学院 (GE)
- 防灾减灾工程学院 (DD)

**测试用户** (4个):
- zhangsan / 123456 (张三 - 计算机学院)
- lisi / 123456 (李四 - 资源环境学院)
- wangwu / 123456 (王五 - 地质学院)
- zhaoliu / 123456 (赵六 - 防灾学院)

**项目数据** (5个):
- 基于深度学习的矿山安全监测系统研究
- 智能防灾减灾预警平台开发
- 地质灾害风险评估模型研究
- 矿山数字孪生技术应用研究
- 地震监测数据分析平台

**论文数据** (5篇):
- 深度学习矿山安全监测
- 智能防灾减灾技术
- 地质灾害风险评估
- 数字孪生应用
- 地震数据分析

**专利数据** (4项):
- 矿山安全监测装置
- 智能防灾预警系统
- 地质灾害监测传感器
- 矿山数字孪生平台

**软件著作权** (3项):
- 矿山安全智能监测系统V1.0
- 防灾减灾预警平台V2.0
- 地震数据分析软件V1.5

**奖励申报** (3项):
- 矿山安全技术创新
- 智能防灾系统研发
- 地质灾害评估技术

---

## 四、启动后端

### 4.1 启动 FastAPI 服务
在 backend 目录下执行：
```bash
python main.py
```

### 4.2 验证后端服务
后端服务默认运行在 `http://localhost:8000`

访问以下地址验证：
- API 文档: http://localhost:8000/docs
- 健康检查: http://localhost:8000/

### 4.3 后端服务说明
- 端口: 8000
- 自动重载: 开发模式下文件修改会自动重启
- API 前缀: `/api/v1`
- 认证方式: JWT Token

---

## 五、启动前端

### 5.1 启动开发服务器
在 frontend 目录下执行：
```bash
npm run dev
```

### 5.2 访问系统
前端服务默认运行在 `http://localhost:5173`

在浏览器中访问: http://localhost:5173

### 5.3 登录系统
使用以下任一账号登录：

**管理员账号**:
- 用户名: admin
- 密码: admin123

**测试账号**:
- 张三: zhangsan / 123456
- 李四: lisi / 123456
- 王五: wangwu / 123456
- 赵六: zhaoliu / 123456

### 5.4 前端服务说明
- 端口: 5173
- 热重载: 支持代码修改后自动刷新
- 构建工具: Vite
- UI 框架: Element Plus + Tailwind CSS

---

## 六、生产环境部署

### 6.1 后端生产部署
1. 修改 `.env` 配置为生产环境参数
2. 使用 Gunicorn 或 Supervisor 管理进程：
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### 6.2 前端生产部署
1. 构建生产版本：
```bash
npm run build
```

2. 将 `dist` 目录部署到 Nginx 或其他 Web 服务器

Nginx 配置示例：
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    root /path/to/dist;
    index index.html;
    
    location / {
        try_files $uri $uri/ /index.html;
    }
    
    location /api/ {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## 七、常见问题

### 7.1 数据库连接失败
- 检查 MySQL 服务是否启动
- 验证 `.env` 中的数据库配置
- 确认数据库用户权限

### 7.2 前端无法访问后端 API
- 检查后端服务是否正常运行
- 验证前端 API 配置 (src/api/index.ts)
- 检查 CORS 跨域配置

### 7.3 管理员账号创建失败
- 确保数据库结构已初始化
- 检查是否已存在 admin 账号
- 删除后重新执行 init_admin.py

### 7.4 测试数据插入错误
- 确保管理员账号已创建
- 检查数据库连接
- 查看错误信息并根据提示修复

---

## 八、快速启动命令总结

### Windows PowerShell
```powershell
# 1. 安装依赖
cd backend; pip install -r requirements.txt; cd ..
cd frontend; npm install; cd ..

# 2. 初始化数据库
mysql -u root -proot < init_db.sql

# 3. 创建管理员
cd backend; python init_admin.py

# 4. 插入测试数据
python insert_test_data.py; cd ..

# 5. 启动服务 (需要两个终端)
# 终端1 - 后端
cd backend; python main.py

# 终端2 - 前端
cd frontend; npm run dev
```

### Linux / macOS
```bash
# 1. 安装依赖
cd backend && pip install -r requirements.txt && cd ..
cd frontend && npm install && cd ..

# 2. 初始化数据库
mysql -u root -proot < init_db.sql

# 3. 创建管理员
cd backend && python init_admin.py

# 4. 插入测试数据
python insert_test_data.py && cd ..

# 5. 启动服务 (需要两个终端)
# 终端1 - 后端
cd backend && python main.py

# 终端2 - 前端
cd frontend && npm run dev
```

---

## 九、系统访问

部署完成后访问：
- **前端界面**: http://localhost:5173
- **后端 API**: http://localhost:8000
- **API 文档**: http://localhost:8000/docs

默认登录账号: **admin / admin123**

---

**部署完成！如有问题，请参考常见问题章节或查看日志输出。**
