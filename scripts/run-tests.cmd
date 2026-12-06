@echo off
cd /d "%~dp0.."
where java >nul 2>&1 || (echo [ERROR] JDK 17+ chua san sang. & exit /b 1)
where node >nul 2>&1 || (echo [ERROR] Node.js chua san sang. & exit /b 1)
where mvn >nul 2>&1 || (echo [ERROR] Maven chua san sang. & exit /b 1)
echo Chay tat ca 41 ca JUnit + Selenium tren Brave...
call mvn "-Dbrowser=brave" "-Dheadless=false" test
exit /b %ERRORLEVEL%
