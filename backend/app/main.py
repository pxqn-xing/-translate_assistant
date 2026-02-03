from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import translate

app = FastAPI(title="AI翻译助手", version="1.0.0")

# 配置CORS，允许Flutter Web访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应该限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(translate.router, tags=["翻译"])


@app.get("/")
async def root():
    return {"message": "AI翻译助手API", "status": "running"}

