from pydantic import BaseModel
from typing import List


class TranslateRequest(BaseModel):
    """翻译请求模型"""
    text: str


class TranslateResponse(BaseModel):
    """翻译响应模型"""
    translation: str
    keywords: List[str]

