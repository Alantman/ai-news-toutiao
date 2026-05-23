#异步引擎
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession,result
#ORM 核心
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
#Python 内置
from datetime import datetime
#列类型
from sqlalchemy import (
    Integer,  # 整数
    String,  # 字符串
    Float,  # 浮点数
    DateTime,  # 日期时间
    Text,  # 长文本
    func, select,  # SQL 函数
)

import os

# 数据库连接 URL，通过环境变量配置
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", "news_app")

ASYNC_DATABASE_URL = f"mysql+aiomysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8"
async_engine=create_async_engine(
    ASYNC_DATABASE_URL,
    echo=True,   #可选，是否打印SQL语句
    pool_size=10,  #设置连接池活跃的连接数
    max_overflow=20,  #允许额外的连接数
)
#创建数据库会话工厂
AsyncSessionLocal=async_sessionmaker(
    bind=async_engine,  #绑定数据库引擎
    class_=AsyncSession,  #指定会话类
    expire_on_commit=False #提交后不关闭会话，不会重新查询数据库
)
#创建数据库会话
async def get_database():
    async with AsyncSessionLocal() as session:
        try:
            yield session  #返回数据库会话给路由处理函数使用
            await session.commit()  #提交事务
        except Exception:
            await session.rollback()  #有异常时回滚事务
            raise
        finally:
            await session.close()  #关闭数据库会话



