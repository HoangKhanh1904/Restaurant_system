@echo off
setlocal
cd /d C:\Restaurant_system

REM Check if Python venv exists
if not exist ".venv\Scripts\python.exe" (
    echo ERROR: Python virtual environment not found!
    echo Please run: python -m venv .venv
    pause
    exit /b 1
)

REM Start Flask API
echo Starting Flask API Server on port 5000...
start "Flask API" ".venv\Scripts\python.exe" api/main.py
timeout /t 2 /nobreak

REM Start HTTP Server
echo Starting HTTP Server on port 8000...
start "HTTP Server" ".venv\Scripts\python.exe" -m http.server 8000 --bind 127.0.0.1

echo.
echo =====================================
echo Web Application Started!
echo =====================================
echo.
echo Access the application at:
echo http://127.0.0.1:8000/login.html
echo.
echo Login credentials:
echo   Username: admin
echo   Password: admin123
echo.
echo API Server: http://localhost:5000
echo.
echo Close these windows when done.
echo =====================================
pause
