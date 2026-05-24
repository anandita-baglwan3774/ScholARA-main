@echo off
REM ScholARA Complete Setup and Start Script
REM This script will:
REM 1. Check prerequisites (Python, Node.js)
REM 2. Create virtual environment
REM 3. Install all dependencies
REM 4. Start both backend and frontend servers

setlocal enabledelayedexpansion

set PROJECT_ROOT=c:\Users\anand\OneDrive\Documents\ScholARA-main

cd /d "%PROJECT_ROOT%"

cls
echo.
echo =====================================================================
echo                  ScholARA - Complete Setup & Launch
echo =====================================================================
echo.

REM Check Python
echo [1/8] Checking prerequisites...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not installed
    pause
    exit /b 1
)
echo   OK: Python found

REM Check Node
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js not installed
    pause
    exit /b 1
)
echo   OK: Node.js found

REM Create venv if needed
echo.
echo [2/8] Setting up Python environment...
if not exist "venv" (
    python -m venv venv
    echo   OK: Created virtual environment
) else (
    echo   OK: Virtual environment exists
)

REM Activate venv and install deps
echo.
echo [3/8] Installing Python dependencies...
call venv\Scripts\activate.bat >nul 2>&1
pip install --upgrade pip --quiet 2>nul
pip install -r requirements.txt --quiet 2>nul
if errorlevel 1 (
    echo   WARNING: Some packages failed but continuing
) else (
    echo   OK: Python packages installed
)

REM Install Node deps
echo.
echo [4/8] Installing frontend dependencies...
cd frontend
npm install --silent 2>nul
if errorlevel 1 (
    echo   WARNING: Some npm packages failed but continuing
) else (
    echo   OK: Node packages installed
)
cd ..

REM Create dirs
echo.
echo [5/8] Creating required directories...
if not exist "uploads" mkdir uploads
if not exist "vector_db" mkdir vector_db
if not exist "logs" mkdir logs
echo   OK: Directories created

REM Check .env
echo.
echo [6/8] Checking configuration...
if exist ".env" (
    echo   OK: .env file exists
) else (
    echo   ERROR: .env file not found
    pause
    exit /b 1
)

REM Import test
echo.
echo [7/8] Validating Python imports...
venv\Scripts\python -c "from backend.core.config import settings; print('OK')" >nul 2>&1
if errorlevel 1 (
    echo   WARNING: Backend import check failed
) else (
    echo   OK: Backend imports validated
)

echo.
echo [8/8] Setup complete!
echo.
echo =====================================================================
echo                     Starting Application
echo =====================================================================
echo.
echo Frontend: http://localhost:5173
echo Backend:  http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
echo [STARTING SERVERS IN NEW WINDOWS]
echo.

REM Start backend in new window
start "ScholARA - Backend (http://localhost:8000)" cmd /k ^
    cd /d "%PROJECT_ROOT%" && ^
    call venv\Scripts\activate.bat && ^
    python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

REM Wait for backend to start
timeout /t 3 /nobreak

REM Start frontend in new window
start "ScholARA - Frontend (http://localhost:5173)" cmd /k ^
    cd /d "%PROJECT_ROOT%\frontend" && ^
    npm run dev

echo.
echo Servers started in separate windows
echo.
echo To stop: Close the server windows or press Ctrl+C in each
echo.
pause
