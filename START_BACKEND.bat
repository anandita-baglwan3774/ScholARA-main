@echo off
REM ScholARA - Backend Startup ONLY
REM Run this in a SEPARATE terminal from the frontend

setlocal enabledelayedexpansion

set PROJECT_ROOT=c:\Users\anand\OneDrive\Documents\ScholARA-main

cd /d "%PROJECT_ROOT%"

echo.
echo ======================================
echo   ScholARA - Backend Server
echo ======================================
echo.

REM Check venv exists
if not exist "venv" (
    echo ERROR: Virtual environment not found
    echo Creating it now...
    python -m venv venv
)

REM Activate venv
call venv\Scripts\activate.bat

echo.
echo Starting FastAPI Backend...
echo Listening on: http://0.0.0.0:8000
echo API Docs:     http://localhost:8000/docs
echo Health Check: http://localhost:8000/health
echo.
echo KEEP THIS TERMINAL OPEN
echo Press Ctrl+C to stop
echo.

REM Start backend
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

pause
