@echo off
REM ScholARA - Manual Step-by-Step Startup

setlocal enabledelayedexpansion

set PROJECT_ROOT=c:\Users\anand\OneDrive\Documents\ScholARA-main

cls
echo.
echo ======================================
echo   ScholARA - Manual Startup
echo ======================================
echo.

cd /d "%PROJECT_ROOT%"

REM Step 1: Verify prerequisites
echo [Step 1] Verifying Python...
python --version
if errorlevel 1 (
    echo.
    echo ERROR: Python not installed!
    echo Please install Python 3.10+ from https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo OK: Python is installed
echo.

REM Step 2: Verify Node
echo [Step 2] Verifying Node.js...
node --version
if errorlevel 1 (
    echo.
    echo ERROR: Node.js not installed!
    echo Please install Node.js 16+ from https://nodejs.org
    echo Make sure Node is added to PATH
    pause
    exit /b 1
)

echo OK: Node.js is installed
echo.

REM Step 3: Create/verify venv
echo [Step 3] Setting up Python environment...
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create venv
        pause
        exit /b 1
    )
    echo Created: venv
) else (
    echo Found: venv
)
echo.

REM Step 4: Activate venv and install
echo [Step 4] Installing Python packages...
call venv\Scripts\activate.bat
echo Upgrading pip...
python -m pip install --upgrade pip --quiet

echo Installing requirements...
python -m pip install -r requirements.txt

if errorlevel 1 (
    echo WARNING: Some packages may have failed
    echo But continuing...
)
echo.

REM Step 5: Install Node packages
echo [Step 5] Installing Node.js packages...
if not exist "frontend\node_modules" (
    echo Installing npm packages (this may take a minute)...
    cd frontend
    npm install
    if errorlevel 1 (
        echo WARNING: npm install had issues
    )
    cd ..
) else (
    echo Found: frontend/node_modules
)
echo.

REM Step 6: Show what to do next
echo ======================================
echo   Setup complete!
echo ======================================
echo.
echo NOW DO THIS IN TWO SEPARATE TERMINALS:
echo.
echo TERMINAL 1 (Backend):
echo   cd c:\Users\anand\OneDrive\Documents\ScholARA-main
echo   venv\Scripts\activate
echo   python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
echo.
echo TERMINAL 2 (Frontend):
echo   cd c:\Users\anand\OneDrive\Documents\ScholARA-main\frontend
echo   npm run dev
echo.
echo THEN:
echo   Open browser: http://localhost:5173
echo.
pause
