from fastapi import APIRouter
from app.api.v1 import auth, users, projects, papers, patents, awards, softwares

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["认证"])
api_router.include_router(users.router, prefix="/users", tags=["用户"])
api_router.include_router(projects.router, prefix="/projects", tags=["项目"])
api_router.include_router(papers.router, prefix="/papers", tags=["论文"])
api_router.include_router(patents.router, prefix="/patents", tags=["专利"])
api_router.include_router(awards.router, prefix="/awards", tags=["奖励申报"])
api_router.include_router(softwares.router, prefix="/softwares", tags=["软件著作权"])
