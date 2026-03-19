from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app.routers.product import router as product_router

# 创建数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="电商产品管理 API",
    description="Vue + FastAPI 电商产品管理系统后端 API",
    version="1.0.0",
)

# CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(product_router)


@app.get("/")
def root():
    return {"message": "电商产品管理 API 运行中", "docs": "/docs"}
