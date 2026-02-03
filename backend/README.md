# AI翻译助手 - 后端

基于 FastAPI 的翻译服务后端，调用硅基流动的 DeepSeek API。

## 功能特性

- 中文到英文翻译
- 智能提取中文和英文关键词
- RESTful API 接口
- CORS 支持（允许前端跨域访问）

## 技术栈

- Python 3.8+
- FastAPI
- OpenAI SDK（兼容硅基流动API）
- Uvicorn

## 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

## 配置

项目根目录已包含 `.env` 文件，配置了硅基流动的 DeepSeek API：

```
API_KEY=sk-cmqgooreofwflmknhvzgqlrucgctzbcbdrivocywhupmenmf
API_BASE_URL=https://api.siliconflow.cn/v1
MODEL_NAME=Pro/deepseek-ai/DeepSeek-V3.2
```

## 运行

```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

服务将在 `http://localhost:8000` 启动。

## API 文档

启动后访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API 接口

### POST /translate

翻译中文到英文并提取关键词。

**请求体：**
```json
{
  "text": "人工智能正在改变世界"
}
```

**响应：**
```json
{
  "translation": "Artificial intelligence is changing the world",
  "keywords": ["人工智能", "改变", "世界", "artificial intelligence", "changing", "world"]
}
```

## 项目结构

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 主入口
│   ├── api/
│   │   ├── __init__.py
│   │   └── translate.py     # 翻译接口
│   ├── services/
│   │   ├── __init__.py
│   │   └── ai_service.py    # AI 模型调用服务
│   └── models/
│       ├── __init__.py
│       └── schemas.py       # 数据模型
├── requirements.txt         # Python 依赖
└── .env                     # 环境变量配置
```

