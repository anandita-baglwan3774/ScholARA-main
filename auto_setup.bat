@echo off
setlocal enabledelayedexpansion

cd /d "c:\Users\anand\OneDrive\Documents\ScholARA-main"

echo.
echo ======================================
echo   ScholARA Automated Setup
echo ======================================
echo.

REM Check Python
echo [1] Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found
    exit /b 1
)
for /f "tokens=2" %%v in ('python --version') do echo OK: Python %%v

REM Check Node
echo [2] Checking Node.js...
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js not found
    exit /b 1
)
for /f %%v in ('node --version') do echo OK: Node.js %%v

REM Create venv
echo [3] Setting up Python environment...
if not exist "venv" (
    python -m venv venv
    echo OK: Virtual environment created
) else (
    echo OK: Virtual environment exists
)

REM Activate venv and install Python deps
echo [4] Installing Python dependencies...
call venv\Scripts\activate.bat
pip install --upgrade pip --quiet 2>nul
pip install -r requirements.txt --quiet 2>nul
echo OK: Python packages installed

REM Install frontend deps
echo [5] Installing Node.js dependencies...
cd frontend
npm install --silent 2>nul
cd ..
echo OK: Node packages installed

REM Create required directories
echo [6] Creating required directories...
if not exist "uploads" mkdir uploads
if not exist "vector_db" mkdir vector_db
if not exist "logs" mkdir logs
echo OK: Directories ready

echo.
echo ======================================
echo   Setup Complete!
echo ======================================
echo.
echo [NEXT STEPS]
echo 1. Start Backend: python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
echo 2. Start Frontend: cd frontend ^&^& npm run dev
echo.

pause
