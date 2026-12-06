@echo off
cd /d "%~dp0.."
where node >nul 2>&1 || (echo [ERROR] Node.js chua duoc cai hoac chua co trong PATH. & exit /b 1)
echo Mo Yuki Store tai http://127.0.0.1:8000/index.html
echo Dung Ctrl+C de tat web server.
node scripts\start-site.cjs
