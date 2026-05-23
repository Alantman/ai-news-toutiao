from fastapi import APIRouter
from openai import OpenAI

from config.ai_conf import DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL, DEEPSEEK_MODEL
from schemas.ai import ChatRequest
from utils.response import success_response

router = APIRouter(prefix="/api/ai", tags=["ai"])

client = OpenAI(api_key=DEEPSEEK_API_KEY, base_url=DEEPSEEK_BASE_URL)


@router.post("/chat")
async def ai_chat(req: ChatRequest):
    response = client.chat.completions.create(
        model=DEEPSEEK_MODEL,
        messages=[
            {"role": "system", "content": "你是一个有帮助的AI助手，请用中文回答问题。"},
            {"role": "user", "content": req.question},
        ],
        temperature=0.7,
        max_tokens=1024,
    )

    answer = response.choices[0].message.content
    return success_response(
        message="AI回复成功",
        data={"question": req.question, "answer": answer},
    )
