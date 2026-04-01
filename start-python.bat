@echo off
chcp 65001 >nul
echo ========================================
echo   悟空邀请码自动获取工具
echo ========================================
echo.

REM 检查 Python 是否安装
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ 错误：未检测到 Python
    echo.
    echo 请先安装 Python 3.8 或更高版本
    echo 下载地址：https://www.python.org/
    pause
    exit /b 1
)

echo ✅ Python 已安装
python --version
echo.

REM 检查依赖是否已安装
python -c "import playwright" 2>nul
if %errorlevel% neq 0 (
    echo ⏳ 正在安装依赖（首次运行需要几分钟）...
    pip install playwright
    if %errorlevel% neq 0 (
        echo ❌ 依赖安装失败
        pause
        exit /b 1
    )
    echo ✅ 依赖安装完成
    echo.
)

echo ========================================
echo 🚀 开始获取邀请码...
echo ========================================
echo.
echo 💡 提示：
echo - 最佳时机：整点前 1-2 分钟（如 9:58）
echo - 超时时间：7 分钟
echo - 按 Ctrl+C 可随时停止
echo.

REM 执行脚本
python grab-invite-now.py

echo.
echo ========================================
echo 程序已结束
echo ========================================
pause
