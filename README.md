# AI翻译助手

一个基于 AI 大模型的中英文翻译助手，包含后端 API 服务和 Flutter Web 前端界面。

## 项目简介

本项目实现了一个完整的翻译应用：
- **后端**：使用 FastAPI 构建 RESTful API，调用硅基流动的 DeepSeek V3.2 模型
- **前端**：使用 Flutter Web 构建现代化的翻译界面
- **功能**：中文翻译成英文，并智能提取中英文关键词

## 技术栈

### 后端
- Python 3.8+
- FastAPI
- OpenAI SDK（兼容硅基流动）
- Uvicorn

### 前端
- Flutter 3.0+
- Dart
- HTTP 包

## 快速开始

### 1. 启动后端服务

```bash
# 进入后端目录
cd backend

# 安装依赖
pip install -r requirements.txt

# 启动服务
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 `http://localhost:8000` 启动。

访问 API 文档：http://localhost:8000/docs

### 2. 启动前端应用

```bash
# 进入前端目录
cd frontend

# 安装依赖
flutter pub get

# 运行 Web 应用
flutter run -d chrome
```

前端应用将在浏览器中打开。

## 项目结构

```
translate_assistant/
├── backend/                    # 后端服务
│   ├── app/
│   │   ├── main.py            # FastAPI 主入口
│   │   ├── api/
│   │   │   └── translate.py   # 翻译接口
│   │   ├── services/
│   │   │   └── ai_service.py  # AI 模型调用
│   │   └── models/
│   │       └── schemas.py     # 数据模型
│   ├── requirements.txt        # Python 依赖
│   ├── .env                   # 环境变量配置
│   └── README.md              # 后端文档
│
├── frontend/                   # Flutter 前端
│   ├── lib/
│   │   ├── main.dart          # 应用入口
│   │   ├── screens/
│   │   │   └── translate_screen.dart  # 翻译界面
│   │   ├── services/
│   │   │   └── api_service.dart       # API 调用
│   │   └── models/
│   │       └── translation.dart       # 数据模型
│   ├── web/
│   │   ├── index.html         # Web 入口
│   │   └── manifest.json      # PWA 配置
│   ├── pubspec.yaml           # Flutter 依赖
│   └── README.md              # 前端文档
│
└── README.md                   # 项目总文档
```

## API 接口

### POST /translate

翻译中文到英文并提取关键词。

**请求：**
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

## 功能特性

### 后端特性
- ✅ RESTful API 设计
- ✅ 调用硅基流动 DeepSeek V3.2 模型
- ✅ 智能提取中英文关键词
- ✅ CORS 跨域支持
- ✅ 自动生成 API 文档

### 前端特性
- ✅ 现代化渐变 UI 设计
- ✅ 响应式布局
- ✅ 实时翻译
- ✅ 加载状态提示
- ✅ 错误处理
- ✅ 关键词标签展示

## 配置说明

### 后端配置

编辑 `backend/.env` 文件：

```env
API_KEY=your_api_key_here
API_BASE_URL=https://api.siliconflow.cn/v1
MODEL_NAME=Pro/deepseek-ai/DeepSeek-V3.2
```

### 前端配置

如需修改后端地址，编辑 `frontend/lib/services/api_service.dart`：

```dart
static const String baseUrl = 'http://localhost:8000';
```

## 使用说明

1. 启动后端服务（端口 8000）
2. 启动前端应用
3. 在输入框中输入中文内容
4. 点击"开始翻译"按钮
5. 查看翻译结果和关键词

## 注意事项

- 确保后端服务先启动
- 前端默认连接 `http://localhost:8000`
- 需要有效的硅基流动 API Key
- Flutter Web 需要 Chrome 浏览器支持

## 开发者

- 后端：FastAPI + DeepSeek API
- 前端：Flutter Web
- AI 模型：硅基流动 DeepSeek V3.2

## 许可证

MIT License

