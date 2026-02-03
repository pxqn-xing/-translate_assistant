@echo off
echo ========================================
echo   AI翻译助手 - 后端服务启动
echo ========================================
echo.

echo [1/2] 激活 conda work 环境...
call conda activate work
if %errorlevel% neq 0 (
    echo 错误: 无法激活 conda work 环境
    echo 请确保已创建 work 环境
    pause
    exit /b 1
)

cd backend

echo [2/2] 启动后端服务...
echo 服务地址: http://localhost:8000
echo API文档: http://localhost:8000/docs
echo.
echo 按 Ctrl+C 停止服务
echo.

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
