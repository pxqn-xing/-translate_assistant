# 🚀 AI翻译助手 - 快速启动指南

## 📋 项目概述

这是一个完整的 AI 翻译应用，包含：
- ✅ **后端 API**：FastAPI + 硅基流动 DeepSeek V3.2
- ✅ **前端界面**：Flutter Web（现代化渐变UI）
- ✅ **核心功能**：中译英 + 智能关键词提取（中英文）

---

## 🎯 快速启动（3步）

### 步骤 1：启动后端服务

**方式一：使用启动脚本（推荐）**
```bash
双击运行: start_backend.bat
```

**方式二：手动启动**
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

✅ 后端启动成功后访问：
- 服务地址：http://localhost:8000
- API 文档：http://localhost:8000/docs

---

### 步骤 2：启动前端应用

**方式一：使用启动脚本（推荐）**
```bash
双击运行: start_frontend.bat
```

**方式二：手动启动**
```bash
cd frontend
flutter pub get
flutter run -d chrome
```

✅ 前端会自动在 Chrome 浏览器中打开

---

### 步骤 3：开始使用

1. 在输入框输入中文（例如："人工智能正在改变世界"）
2. 点击"开始翻译"按钮
3. 查看英文翻译和关键词标签

---

## 📁 项目结构

```
translate_assistant/
│
├── backend/                      # 后端服务
│   ├── app/
│   │   ├── main.py              # FastAPI 入口
│   │   ├── api/translate.py     # 翻译接口
│   │   ├── services/ai_service.py  # AI 调用
│   │   └── models/schemas.py    # 数据模型
│   ├── requirements.txt         # Python 依赖
│   └── .env                     # API 配置（已配置）
│
├── frontend/                     # Flutter 前端
│   ├── lib/
│   │   ├── main.dart            # 应用入口
│   │   ├── screens/translate_screen.dart  # 翻译界面
│   │   ├── services/api_service.dart      # API 调用
│   │   └── models/translation.dart        # 数据模型
│   ├── web/                     # Web 资源
│   └── pubspec.yaml             # Flutter 依赖
│
├── start_backend.bat            # 后端启动脚本
├── start_frontend.bat           # 前端启动脚本
└── README.md                    # 项目文档
```

---

## 🔧 技术栈

| 模块 | 技术 |
|------|------|
| 后端框架 | FastAPI |
| AI 模型 | 硅基流动 DeepSeek V3.2 |
| 前端框架 | Flutter Web |
| 编程语言 | Python + Dart |
| API 调用 | OpenAI SDK (兼容) |

---

## 🎨 界面特性

- 🌌 深色渐变背景（紫蓝色调）
- 💫 现代化卡片设计
- 🏷️ 彩色关键词标签
- ⚡ 实时加载动画
- 📱 响应式布局

---

## 📡 API 接口

### POST /translate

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
  "keywords": [
    "人工智能", "改变", "世界",
    "artificial intelligence", "changing", "world"
  ]
}
```

---

## ⚙️ 配置说明

### 后端配置（已配置完成）

文件：`backend/.env`
```env
API_KEY=sk-cmqgooreofwflmknhvzgqlrucgctzbcbdrivocywhupmenmf
API_BASE_URL=https://api.siliconflow.cn/v1
MODEL_NAME=Pro/deepseek-ai/DeepSeek-V3.2
```

### 前端配置

如需修改后端地址，编辑 `frontend/lib/services/api_service.dart`：
```dart
static const String baseUrl = 'http://localhost:8000';
```

---

## 🐛 常见问题

### 1. 后端启动失败
- 检查 Python 版本（需要 3.8+）
- 确保已安装依赖：`pip install -r requirements.txt`
- 检查端口 8000 是否被占用

### 2. 前端启动失败
- 检查 Flutter 是否已安装：`flutter --version`
- 运行 `flutter pub get` 安装依赖
- 确保 Chrome 浏览器已安装

### 3. 翻译失败
- 确认后端服务已启动
- 检查 API Key 是否有效
- 查看后端日志排查错误

### 4. 跨域问题
- 后端已配置 CORS，允许所有来源
- 如仍有问题，检查浏览器控制台

---

## 📝 开发说明

### 后端开发
```bash
cd backend
# 启动开发服务器（自动重载）
uvicorn app.main:app --reload
```

### 前端开发
```bash
cd frontend
# 热重载开发
flutter run -d chrome
```

---

## 🎓 学习资源

- [FastAPI 文档](https://fastapi.tiangolo.com/)
- [Flutter 文档](https://flutter.dev/docs)
- [硅基流动 API](https://siliconflow.cn/)

---

## 📄 许可证

MIT License

---

## 👨‍💻 作者

AI翻译助手项目

**祝您使用愉快！** 🎉

