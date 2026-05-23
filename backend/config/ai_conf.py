import os

# DeepSeek API 配置
# API Key 通过环境变量 DEEPSEEK_API_KEY 设置，未设置则使用占位值
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
DEEPSEEK_BASE_URL = "https://api.deepseek.com/v1"
DEEPSEEK_MODEL = "deepseek-chat"
