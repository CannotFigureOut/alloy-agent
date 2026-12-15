@echo off
cd /d %~dp0

if not exist .env (
    echo [错误] 未找到 .env 文件。
    echo 请先复制 .env.example 为 .env，并填写：
    echo   LLM_API_KEY=你自己的大模型密钥
    echo   NEO4J_PASSWORD=你的Neo4j密码或占位密码
    pause
    exit /b 1
)

if not exist .venv (
    echo 正在创建虚拟环境...
    python -m venv .venv
)

call .venv\Scripts\activate
python -m pip install -r requirements.txt

echo.
echo 请确认 Neo4j 已启动（http://localhost:7474 可打开）。
echo 首次运行如需恢复作者的图谱数据，请先执行：
echo   python import_seed_graph.py --clear
echo.
pause

python -m streamlit run app.py