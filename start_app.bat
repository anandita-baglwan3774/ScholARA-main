@echo off
REM ScholARA - Start Application (Backend + Frontend)

setlocal enabledelayedexpansion

set PROJECT_ROOT=c:\Users\anand\OneDrive\Documents\ScholARA-main
cd /d "%PROJECT_ROOT%"

echo.
echo ======================================
echo   ScholARA - Starting Application
echo ======================================
echo.

REM Check if venv exists
if not exist "venv\" (
    echo ERROR: Virtual environment not found. Run run_setup.bat first.
    pause
    exit /b 1
)

REM Activate venv
call venv\Scripts\activate.bat

echo Starting servers...
echo.
echo [1] Backend at http://localhost:8000
echo [2] Frontend at http://localhost:5173
echo.
echo Press Ctrl+C in each terminal to stop
echo.

REM Start backend in background using start command
echo Starting backend...
start "ScholARA Backend" cmd /k python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

REM Wait a moment for backend to start
timeout /t 3 /nobreak

REM Start frontend in new window
echo Starting frontend...
cd frontend
start "ScholARA Frontend" cmd /k npm run dev

echo.
echo Application started!
echo Frontend: http://localhost:5173
echo Backend:  http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
pause
