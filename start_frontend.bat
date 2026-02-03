@echo off
echo ========================================
echo   AI翻译助手 - 前端应用启动
echo ========================================
echo.

cd frontend

echo [1/2] 检查 Flutter 环境...
flutter --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未检测到 Flutter 环境
    echo 请先安装 Flutter SDK: https://flutter.dev/docs/get-started/install
    pause
    exit /b 1
)

echo [2/2] 启动 Flutter Web 应用...
echo.
echo 提示: 首次运行会自动安装依赖
echo.

flutter run -d chrome

pause

