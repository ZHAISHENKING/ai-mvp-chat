@echo off
chcp 65001 > nul
echo.
echo ================================
echo   启动智能体对话程序
echo ================================
echo.

if not exist venv\Scripts\activate.bat (
    echo ❌ 虚拟环境未找到，请先运行 install_helper.bat 安装环境
    echo.
    goto end
)

echo 正在激活虚拟环境...
call venv\Scripts\activate.bat

echo 正在检查依赖...
pip list | findstr langchain >nul
if %errorlevel% neq 0 (
    echo 正在安装依赖包...
    pip install -r requirements.txt
    echo.
)

echo 正在启动智能体对话程序...
echo.
python main.py

:end
echo.
echo 按任意键退出...
pause > nul