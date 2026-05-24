@echo off
REM ScholARA - Troubleshooting Diagnostic Script
REM Run this to find out what's wrong

setlocal enabledelayedexpansion

set PROJECT_ROOT=c:\Users\anand\OneDrive\Documents\ScholARA-main

cd /d "%PROJECT_ROOT%"

cls
echo.
echo ======================================
echo   ScholARA - Diagnostics
echo ======================================
echo.

REM Test 1: Python
echo [1/8] Checking Python...
python --version
if errorlevel 1 (
    echo ERROR: Python not found or not in PATH
    goto :error
)

REM Test 2: Node
echo.
echo [2/8] Checking Node.js...
node --version
if errorlevel 1 (
    echo ERROR: Node.js not found or not in PATH
    goto :error
)

REM Test 3: npm
echo.
echo [3/8] Checking npm...
npm --version
if errorlevel 1 (
    echo ERROR: npm not found
    goto :error
)

REM Test 4: venv
echo.
echo [4/8] Checking virtual environment...
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create venv
        goto :error
    )
    echo OK: venv created
) else (
    echo OK: venv exists
)

REM Test 5: Python packages
echo.
echo [5/8] Checking Python packages...
venv\Scripts\python -c "import fastapi; print('OK: FastAPI available')"
if errorlevel 1 (
    echo ERROR: FastAPI not installed
    echo Installing requirements.txt...
    venv\Scripts\pip install -r requirements.txt
)

REM Test 6: Node packages
echo.
echo [6/8] Checking Node packages...
if not exist "frontend\node_modules" (
    echo Node modules not found
    echo Installing npm packages...
    cd frontend
    npm install
    cd ..
) else (
    echo OK: node_modules exist
)

REM Test 7: Config
echo.
echo [7/8] Checking configuration...
if not exist ".env" (
    echo ERROR: .env file not found
    goto :error
) else (
    echo OK: .env exists
)

REM Test 8: Backend imports
echo.
echo [8/8] Testing backend imports...
venv\Scripts\python -c "from backend.core.config import settings; print('OK: Backend config loads')"
if errorlevel 1 (
    echo ERROR: Backend import failed
    echo Trying to diagnose...
    venv\Scripts\python -c "import backend"
    goto :error
)

echo.
echo ======================================
echo   All checks passed!
echo ======================================
echo.
echo Next: Try these commands:
echo.
echo Option 1 - Automated:
echo   python fullstartup.py
echo.
echo Option 2 - Backend only:
echo   venv\Scripts\activate
echo   python -m uvicorn backend.main:app --reload
echo.
echo Option 3 - Frontend only:
echo   cd frontend
echo   npm run dev
echo.
pause
goto :end

:error
echo.
echo ======================================
echo   ERRORS FOUND
echo ======================================
echo.
echo Please provide this output when asking for help
pause
goto :end

:end
