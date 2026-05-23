# AI 新闻头条

基于 FastAPI + Vue 3 的 AI 新闻聚合应用，集成 DeepSeek AI 智能问答。

## 技术栈

- **后端**: FastAPI + SQLAlchemy (异步) + MySQL + Redis
- **前端**: Vue 3 + Vite + Vue Router + Axios
- **AI**: DeepSeek Chat API

## 项目结构

```
ai-news-toutiao/
├── backend/          # FastAPI 后端
│   ├── config/       # 数据库、Redis、AI 配置
│   ├── models/       # SQLAlchemy 数据模型
│   ├── schemas/      # Pydantic 请求/响应模型
│   ├── crud/         # 数据库操作层
│   ├── routers/      # API 路由
│   ├── utils/        # 工具函数（认证、加密等）
│   └── main.py       # 应用入口
├── frontend/         # Vue 3 前端
│   ├── src/
│   │   ├── views/    # 页面组件
│   │   ├── router/   # 路由配置
│   │   └── components/
│   └── package.json
└── README.md
```

## 快速开始

### 环境要求

- Python 3.10+
- Node.js 18+
- MySQL 8.0+
- Redis（可选，用于缓存）

### 1. 配置环境变量

```bash
# 后端配置
cp backend/.env.example backend/.env
# 编辑 backend/.env，填入你的数据库密码和 DeepSeek API Key
```

### 2. 启动后端

```bash
cd backend
python -m venv .venv
pip install fastapi uvicorn sqlalchemy aiomysql pymysql redis bcrypt openai

# 加载环境变量
set -a && source .env && set +a  # Linux/Mac
# 或者手动设置环境变量

python -m uvicorn main:app --host 127.0.0.1 --port 8002 --reload
```

### 3. 启动前端

```bash
cd frontend
npm install
npx vite --host 127.0.0.1 --port 5173
```

### 4. 浏览器访问

打开 http://127.0.0.1:5173

## 功能

- 新闻分类浏览与分页加载
- 热搜排行榜
- 新闻详情页与相关推荐
- 用户注册/登录
- 新闻收藏
- 用户信息编辑与密码修改
- **AI 智能问答**（DeepSeek）

## API 端点

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/news/categories | 新闻分类 |
| GET | /api/news/list | 新闻列表（分页） |
| GET | /api/news/detail | 新闻详情 |
| GET | /api/news/hot | 热搜榜 |
| POST | /api/user/register | 用户注册 |
| POST | /api/user/login | 用户登录 |
| GET | /api/user/info | 用户信息 |
| PUT | /api/user/update | 更新资料 |
| PUT | /api/user/update/password | 修改密码 |
| POST | /api/ai/chat | AI 问答 |
