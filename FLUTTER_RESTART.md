# Flutter Web 前端重启指南

## 问题原因
index.html 使用了旧版的 Flutter Web 初始化方式，已更新为新版本。

## 重启步骤

### 方式一：在当前终端重启（推荐）

1. 在 PowerShell 终端中按 `r` 键进行热重载
2. 如果不行，按 `R` 键进行热重启
3. 如果还是不行，按 `q` 退出，然后重新运行：

```bash
flutter run -d web-server
```

### 方式二：完全重启

1. 在 PowerShell 中按 `q` 退出当前应用
2. 重新运行：

```bash
cd frontend
flutter run -d web-server
```

3. 访问终端显示的地址（例如：http://localhost:49554）

### 方式三：使用 Chrome 浏览器

如果 web-server 模式有问题，可以尝试：

```bash
flutter run -d chrome
```

## 修复内容

已将 index.html 中的：
```javascript
_flutter.loader.loadEntrypoint({...})  // 旧版本
```

更新为：
```javascript
_flutter.loader.load()  // 新版本
```

## 预期结果

重启后应该能看到：
- 深色渐变背景（紫蓝色）
- "AI 翻译助手" 标题
- 中文输入框
- "开始翻译" 按钮

## 如果还是空白

请检查浏览器控制台（F12）是否有错误信息，并告诉我具体的错误内容。

