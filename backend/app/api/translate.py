from fastapi import APIRouter, HTTPException
from app.models.schemas import TranslateRequest, TranslateResponse
from app.services.ai_service import AIService

router = APIRouter()
ai_service = AIService()


@router.post("/translate", response_model=TranslateResponse)
async def translate(request: TranslateRequest):
    """翻译接口：中文翻译成英文并提取关键词"""
    try:
        if not request.text or not request.text.strip():
            raise HTTPException(status_code=400, detail="文本内容不能为空")
        
        result = await ai_service.translate_and_extract_keywords(request.text)
        
        return TranslateResponse(
            translation=result["translation"],
            keywords=result["keywords"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"翻译失败: {str(e)}")

