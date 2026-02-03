import os
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()


class AIService:
    """AI翻译服务，调用硅基流动的DeepSeek API"""
    
    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("API_KEY"),
            base_url=os.getenv("API_BASE_URL")
        )
        self.model = os.getenv("MODEL_NAME")
    
    async def translate_and_extract_keywords(self, text: str) -> dict:
        """翻译中文到英文，并提取中英文关键词"""
        
        prompt = f"""请将以下中文翻译成英文，并提取关键词。

要求：
1. 提供准确的英文翻译
2. 从原文中提取3-5个中文关键词
3. 从译文中提取3-5个英文关键词

请以JSON格式返回，格式如下：
{{
  "translation": "英文翻译",
  "chinese_keywords": ["中文关键词1", "中文关键词2", "中文关键词3"],
  "english_keywords": ["keyword1", "keyword2", "keyword3"]
}}

中文原文：{text}"""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "你是一个专业的翻译助手，擅长中英文翻译和关键词提取。"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )
        
        result_text = response.choices[0].message.content.strip()
        
        # 提取JSON内容
        if "```json" in result_text:
            result_text = result_text.split("```json")[1].split("```")[0].strip()
        elif "```" in result_text:
            result_text = result_text.split("```")[1].split("```")[0].strip()
        
        result = json.loads(result_text)
        
        # 合并中英文关键词
        all_keywords = result.get("chinese_keywords", []) + result.get("english_keywords", [])
        
        return {
            "translation": result.get("translation", ""),
            "keywords": all_keywords
        }

