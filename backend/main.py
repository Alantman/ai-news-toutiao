from fastapi import FastAPI
from routers import news, users, favorite, history, ai
from fastapi.middleware.cors import CORSMiddleware
from utils.exception_handlers import register_exception_handlers

app = FastAPI()

#注册异常处理器
register_exception_handlers(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   #允许所有源访问, 生产环境请指定允许的源
    allow_credentials=True,  #允许携带cookie
    allow_methods=["*"],  #允许所有方法
    allow_headers=["*"],  #允许所有头部
)


@app.get("/")
async def root():
    return {"message": "Hello World"}



#挂载路由
app.include_router(news.router)
app.include_router(users.router)

app.include_router(favorite.router)
app.include_router(history.router)
app.include_router(ai.router)