@echo off
REM Quick test - verify system is ready to start

cd c:\Users\anand\OneDrive\Documents\ScholARA-main

echo Checking Python...
python --version || (echo ERROR: Python not found & pause & exit /b 1)

echo Checking Node...
node --version || (echo ERROR: Node not found & pause & exit /b 1)

echo Checking venv...
if not exist venv (
    echo Creating venv...
    python -m venv venv
)

echo Checking packages...
venv\Scripts\python -c "import fastapi, sqlalchemy, langchain" || (
    echo Installing packages...
    venv\Scripts\pip install -r requirements.txt -q
)

echo Checking frontend...
if not exist "frontend\node_modules" (
    echo Installing npm packages...
    cd frontend
    npm install --silent
    cd ..
)

echo.
echo ✓ System ready! Run one of these:
echo.
echo 1. python fullstartup.py
echo 2. START_HERE.bat
echo 3. Manual (two terminals):
echo    - Terminal 1: venv\Scripts\activate ^& python -m uvicorn backend.main:app --reload
echo    - Terminal 2: cd frontend ^& npm run dev
echo.
