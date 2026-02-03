# AI翻译助手 - 前端

基于 Flutter Web 的翻译助手前端界面。

## 功能特性

- 中文输入框
- 一键翻译按钮
- 翻译结果展示
- 关键词标签展示
- 现代化渐变UI设计
- 响应式布局

## 技术栈

- Flutter 3.0+
- Dart
- HTTP 包（API 调用）

## 安装依赖

确保已安装 Flutter SDK，然后运行：

```bash
cd frontend
flutter pub get
```

## 配置

修改 `lib/services/api_service.dart` 中的后端地址（如需要）：

```dart
static const String baseUrl = 'http://localhost:8000';
```

## 运行

### Web 平台

```bash
cd frontend
flutter run -d chrome
```

或者构建生产版本：

```bash
flutter build web
```

构建产物在 `build/web/` 目录下。

## 项目结构

```
frontend/
├── lib/
│   ├── main.dart                      # 应用入口
│   ├── screens/
│   │   └── translate_screen.dart      # 翻译界面
│   ├── services/
│   │   └── api_service.dart           # API 调用服务
│   └── models/
│       └── translation.dart           # 数据模型
├── web/
│   ├── index.html                     # Web 入口页面
│   └── manifest.json                  # PWA 配置
└── pubspec.yaml                       # Flutter 依赖配置
```

## 界面预览

- 深色渐变背景（紫蓝色调）
- 大标题 + 副标题
- 多行文本输入框
- 渐变翻译按钮
- 结果卡片展示
- 彩色关键词标签

## 使用说明

1. 在输入框中输入中文内容
2. 点击"开始翻译"按钮
3. 等待翻译结果
4. 查看英文翻译和提取的关键词

