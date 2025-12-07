from app.db.database import SessionLocal
from app.models.user import User, Department
from app.models.project import Project, ProjectMember, ProjectFund
from app.models.achievement import Paper, Patent, SoftwareCopyright
from app.models.award import AwardApply
from app.core.security import get_password_hash
from datetime import date, datetime

db = SessionLocal()

# 部门数据
departments_data = [
    {"name": "计算机科学与技术学院", "code": "CS"},
    {"name": "资源与环境工程学院", "code": "RE"},
    {"name": "地质工程学院", "code": "GE"},
    {"name": "防灾减灾工程学院", "code": "DD"}
]

for dept_data in departments_data:
    existing = db.query(Department).filter(Department.name == dept_data["name"]).first()
    if not existing:
        dept = Department(**dept_data)
        db.add(dept)
db.commit()

print("部门数据插入完成")

# 用户数据
users_data = [
    {"username": "zhangsan", "full_name": "张三", "email": "zhangsan@example.com",
     "password": "123456", "department_id": 1},
    {"username": "lisi", "full_name": "李四", "email": "lisi@example.com",
     "password": "123456", "department_id": 2},
    {"username": "wangwu", "full_name": "王五", "email": "wangwu@example.com",
     "password": "123456", "department_id": 3},
    {"username": "zhaoliu", "full_name": "赵六", "email": "zhaoliu@example.com",
     "password": "123456", "department_id": 4}
]

users = []
for user_data in users_data:
    existing = db.query(User).filter(User.username == user_data["username"]).first()
    if not existing:
        user = User(
            username=user_data["username"],
            full_name=user_data["full_name"],
            email=user_data["email"],
            hashed_password=get_password_hash(user_data["password"]),
            department_id=user_data["department_id"]
        )
        db.add(user)
        users.append(user)
db.commit()

print("用户数据插入完成")

# 重新查询用户获取 ID
user_zhangsan = db.query(User).filter(User.username == "zhangsan").first()
user_lisi = db.query(User).filter(User.username == "lisi").first()
user_wangwu = db.query(User).filter(User.username == "wangwu").first()
user_zhaoliu = db.query(User).filter(User.username == "zhaoliu").first()

# 项目数据
projects = [
    Project(
        title="基于深度学习的矿山安全监测系统研究",
        category="国家自然科学基金",
        department_id=1,
        leader_id=user_zhangsan.id if user_zhangsan else None,
        start_date=date(2024, 1, 1),
        end_date=date(2026, 12, 31),
        status="进行中",
        summary="研究深度学习在矿山安全监测中的应用"
    ),
    Project(
        title="智能防灾减灾预警平台开发",
        category="省部级重点项目",
        department_id=4,
        leader_id=user_zhaoliu.id if user_zhaoliu else None,
        start_date=date(2023, 6, 1),
        end_date=date(2025, 5, 31),
        status="进行中",
        summary="开发智能化防灾减灾预警系统"
    ),
    Project(
        title="地质灾害风险评估模型研究",
        category="横向课题",
        department_id=3,
        leader_id=user_wangwu.id if user_wangwu else None,
        start_date=date(2024, 3, 1),
        end_date=date(2024, 12, 31),
        status="进行中",
        summary="建立地质灾害风险评估数学模型"
    ),
    Project(
        title="矿山数字孿生技术应用研究",
        category="校级青年基金",
        department_id=2,
        leader_id=user_lisi.id if user_lisi else None,
        start_date=date(2024, 9, 1),
        end_date=date(2025, 8, 31),
        status="已立项",
        summary="研究数字孿生技术在矿山管理中的应用"
    ),
    Project(
        title="地震监测数据分析平台",
        category="企业委托项目",
        department_id=4,
        leader_id=user_zhaoliu.id if user_zhaoliu else None,
        start_date=date(2023, 1, 1),
        end_date=date(2024, 12, 31),
        status="已结题",
        summary="开发地震监测数据分析与可视化平台"
    )
]
for project in projects:
    db.add(project)
db.commit()

# 项目成员
if user_zhangsan and user_lisi and user_wangwu and user_zhaoliu:
    # 重新查询项目获取 ID
    project_1 = db.query(Project).filter(Project.title == "基于深度学习的矿山安全监测系统研究").first()
    project_2 = db.query(Project).filter(Project.title == "智能防灾减灾预警平台开发").first()
    project_3 = db.query(Project).filter(Project.title == "地质灾害风险评估模型研究").first()
    project_4 = db.query(Project).filter(Project.title == "矿山数字孿生技术应用研究").first()
    project_5 = db.query(Project).filter(Project.title == "地震监测数据分析平台").first()

    project_members = [
        ProjectMember(project_id=project_1.id, user_id=user_zhangsan.id, role="项目负责人") if project_1 else None,
        ProjectMember(project_id=project_1.id, user_id=user_lisi.id, role="主要参与人") if project_1 else None,
        ProjectMember(project_id=project_2.id, user_id=user_zhaoliu.id, role="项目负责人") if project_2 else None,
        ProjectMember(project_id=project_2.id, user_id=user_wangwu.id, role="主要参与人") if project_2 else None,
        ProjectMember(project_id=project_3.id, user_id=user_wangwu.id, role="项目负责人") if project_3 else None,
        ProjectMember(project_id=project_4.id, user_id=user_lisi.id, role="项目负责人") if project_4 else None,
        ProjectMember(project_id=project_5.id, user_id=user_zhaoliu.id, role="项目负责人") if project_5 else None
    ]
    for member in project_members:
        if member:
            db.add(member)
    db.commit()

    print("项目成员数据插入完成")

    # 项目经费
    project_funds = [
        ProjectFund(project_id=project_1.id, total_amount=500000.00, currency="CNY") if project_1 else None,
        ProjectFund(project_id=project_2.id, total_amount=800000.00, currency="CNY") if project_2 else None,
        ProjectFund(project_id=project_3.id, total_amount=150000.00, currency="CNY") if project_3 else None,
        ProjectFund(project_id=project_4.id, total_amount=50000.00, currency="CNY") if project_4 else None,
        ProjectFund(project_id=project_5.id, total_amount=300000.00, currency="CNY") if project_5 else None
    ]
    for fund in project_funds:
        if fund:
            db.add(fund)
    db.commit()

    print("项目经费数据插入完成")

# 论文数据
papers = [
    Paper(
        title="Deep Learning-Based Mine Safety Monitoring System",
        journal="Safety Science",
        publish_date=date(2024, 6, 15),
        doi="10.1016/j.ssci.2024.06.001",
        corresponding_author_id=user_zhangsan.id if user_zhangsan else None,
        abstract="本文提出了一种基于深度学习的矿山安全监测系统..."
    ),
    Paper(
        title="智能防灾减灾预警技术研究进展",
        journal="中国安全科学学报",
        publish_date=date(2024, 3, 20),
        doi="10.16265/j.cnki.issn1003-3033.2024.03.001",
        corresponding_author_id=user_zhaoliu.id if user_zhaoliu else None,
        abstract="综述了智能防灾减灾预警技术的最新研究进展..."
    ),
    Paper(
        title="地质灾害风险评估方法综述",
        journal="地质学报",
        publish_date=date(2024, 8, 10),
        doi="10.3969/j.issn.0001-5717.2024.08.001",
        corresponding_author_id=user_wangwu.id if user_wangwu else None,
        abstract="系统总结了地质灾害风险评估的主要方法..."
    ),
    Paper(
        title="数字孿生技术在矿山智能化中的应用",
        journal="煤炭学报",
        publish_date=date(2024, 5, 25),
        doi="10.13225/j.cnki.jccs.2024.0501",
        corresponding_author_id=user_lisi.id if user_lisi else None,
        abstract="探讨了数字孿生技术在矿山智能化建设中的应用..."
    ),
    Paper(
        title="Seismic Data Analysis Using Machine Learning",
        journal="Geophysical Journal International",
        publish_date=date(2023, 11, 30),
        doi="10.1093/gji/ggad450",
        corresponding_author_id=user_zhaoliu.id if user_zhaoliu else None,
        abstract="This paper presents a machine learning approach for seismic data analysis..."
    )
]
for paper in papers:
    db.add(paper)
db.commit()

# 专利数据
patents = [
    Patent(
        title="一种基于物联网的矿山安全监测装置",
        patent_no="ZL202410123456.7",
        inventors="张三;李四;王五",
        apply_date=date(2024, 2, 15),
        status="已授权"
    ),
    Patent(
        title="智能防灾预警系统及方法",
        patent_no="ZL202310234567.8",
        inventors="赵六;张三",
        apply_date=date(2023, 5, 20),
        status="已授权"
    ),
    Patent(
        title="地质灾害监测传感器网络",
        patent_no="CN202410345678.9",
        inventors="王五;李四",
        apply_date=date(2024, 7, 10),
        status="实质审查"
    ),
    Patent(
        title="矿山数字孪生可视化平台",
        patent_no="CN202410456789.0",
        inventors="李四;张三;赵六",
        apply_date=date(2024, 9, 5),
        status="初审"
    )
]
for patent in patents:
    db.add(patent)
db.commit()

# 软件著作权
softwares = [
    SoftwareCopyright(
        name="矿山安全智能监测系统V1.0",
        reg_no="2024SR0123456",
        author="三河防灾科技学院"
    ),
    SoftwareCopyright(
        name="防灾减灾预警平台V2.0",
        reg_no="2023SR0234567",
        author="三河防灾科技学院"
    ),
    SoftwareCopyright(
        name="地震数据分析软件V1.5",
        reg_no="2024SR0345678",
        author="三河防灾科技学院"
    )
]
for software in softwares:
    db.add(software)
db.commit()

# 奖励申报
awards = [
    AwardApply(
        title="矿山安全智能监测技术创新与应用",
        apply_year=2024,
        apply_unit="三河防灾科技学院",
        status="已提交"
    ),
    AwardApply(
        title="智能防灾减灾预警系统研发",
        apply_year=2024,
        apply_unit="三河防灾科技学院",
        status="评审中"
    ),
    AwardApply(
        title="地质灾害风险评估关键技术研究",
        apply_year=2023,
        apply_unit="三河防灾科技学院",
        status="已获奖"
    )
]
for award in awards:
    db.add(award)
db.commit()

print("="*50)
print("测试数据插入成功!")
print("="*50)
print(f"部门: {db.query(Department).count()} 条")
print(f"用户: {db.query(User).count()} 条")
print(f"项目: {db.query(Project).count()} 条")
print(f"论文: {db.query(Paper).count()} 条")
print(f"专利: {db.query(Patent).count()} 条")
print(f"软件著作权: {db.query(SoftwareCopyright).count()} 条")
print(f"奖励申报: {db.query(AwardApply).count()} 条")
print("="*50)
print("\n测试账号:")
print("管理员 - admin / admin123")
print("张三 - zhangsan / 123456")
print("李四 - lisi / 123456")
print("王五 - wangwu / 123456")
print("赵六 - zhaoliu / 123456")
print("=" * 50)

db.close()
