@echo off
chcp 65001 > nul
echo.
echo ================================
echo   Python 环境安装指导脚本
echo ================================
echo.

echo 正在检查 Python 安装状态...
echo.

python --version >nul 2>&1
if %errorlevel% == 0 (
    echo ✅ Python 已安装，版本信息：
    python --version
    echo.
    echo 正在创建虚拟环境...
    python -m venv venv
    if exist venv\Scripts\activate.bat (
        echo ✅ 虚拟环境创建成功！
        echo.
        echo 正在激活虚拟环境...
        call venv\Scripts\activate.bat
        echo.
        echo 正在安装项目依赖...
        pip install -r requirements.txt
        echo.
        echo ✅ 项目环境配置完成！
        echo.
        echo 📝 接下来的步骤：
        echo 1. 编辑 .env 文件，设置你的通义千问 API 密钥
        echo 2. 运行: python main.py
        echo.
    ) else (
        echo ❌ 虚拟环境创建失败
    )
) else (
    echo ❌ 未检测到 Python 安装
    echo.
    echo 📋 请按以下步骤安装 Python：
    echo.
    echo 方法1：从官网安装 (推荐)
    echo 1. 访问: https://www.python.org/downloads/
    echo 2. 下载最新版本 Python 3.11 或 3.12
    echo 3. 运行安装程序，务必勾选 "Add Python to PATH"
    echo 4. 安装完成后重新运行此脚本
    echo.
    echo 方法2：使用 Windows Store
    echo 1. 打开 Microsoft Store
    echo 2. 搜索 "Python"
    echo 3. 安装官方版本
    echo 4. 安装完成后重新运行此脚本
    echo.
)

echo.
echo 按任意键退出...
pause > nul