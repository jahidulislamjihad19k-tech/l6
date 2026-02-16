@echo off
title EVILARMYGAMERS Bot API Server
color 0A

echo.
echo ========================================
echo   EVILARMYGAMERS Bot API Server
echo ========================================
echo.
echo Starting API server...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed!
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

REM Check if requirements are installed
echo Checking dependencies...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo.
)

REM Start the API server
echo.
echo ========================================
echo   API Server Starting...
echo ========================================
echo.
echo API will be available at:
echo   http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python bot_api.py

pause
