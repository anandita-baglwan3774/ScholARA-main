@echo off
REM ScholARA - Full Automated Setup & Launch

setlocal enabledelayedexpansion

REM Set project root
set PROJECT_ROOT=c:\Users\anand\OneDrive\Documents\ScholARA-main
cd /d "%PROJECT_ROOT%"

echo.
echo ======================================
echo   ScholARA Autonomous Setup v1.0
echo ======================================
echo.

REM Step 1: Check prerequisites
echo [STEP 1/7] Checking prerequisites...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not installed
    pause
    exit /b 1
)
echo   OK: Python found

node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js not installed
    pause
    exit /b 1
)
echo   OK: Node.js found

npm --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: npm not found
    pause
    exit /b 1
)
echo   OK: npm found

REM Step 2: Create Python venv
echo.
echo [STEP 2/7] Setting up Python virtual environment...
if not exist "venv\" (
    python -m venv venv
    echo   OK: Virtual environment created
) else (
    echo   OK: Virtual environment exists
)

REM Step 3: Install Python dependencies
echo.
echo [STEP 3/7] Installing Python dependencies...
call venv\Scripts\activate.bat
pip install --upgrade pip --quiet 2>nul
pip install -r requirements.txt --quiet 2>nul
if errorlevel 1 (
    echo   WARNING: Some packages had issues, but continuing...
) else (
    echo   OK: Python packages installed
)

REM Step 4: Install Node dependencies
echo.
echo [STEP 4/7] Installing Node.js dependencies...
cd "%PROJECT_ROOT%\frontend"
call npm install --silent 2>nul
cd "%PROJECT_ROOT%"
if errorlevel 1 (
    echo   WARNING: Some npm packages had issues, but continuing...
) else (
    echo   OK: Node packages installed
)

REM Step 5: Create required directories
echo.
echo [STEP 5/7] Creating required directories...
if not exist "uploads" mkdir uploads
if not exist "vector_db" mkdir vector_db
if not exist "logs" mkdir logs
echo   OK: Directories created

REM Step 6: Verify .env
echo.
echo [STEP 6/7] Checking environment configuration...
if exist ".env" (
    echo   OK: .env file exists
) else (
    echo   WARNING: .env file not found
)

REM Step 7: Show completion message
echo.
echo ======================================
echo   Setup Complete!
echo ======================================
echo.
echo NEXT: Start the application in 2 terminals:
echo.
echo Terminal 1 (BACKEND):
echo   cd "%PROJECT_ROOT%"
echo   venv\Scripts\activate
echo   python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
echo.
echo Terminal 2 (FRONTEND):
echo   cd "%PROJECT_ROOT%\frontend"
echo   npm run dev
echo.
echo Frontend: http://localhost:5173
echo Backend:  http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
pause
