@echo off
REM Test if backend is running and responding

echo.
echo Testing Backend Connection...
echo.

REM Try to ping backend
echo Testing: http://localhost:8000/health

curl -s http://localhost:8000/health > nul 2>&1
if errorlevel 1 (
    echo.
    echo ❌ BACKEND NOT RUNNING
    echo.
    echo You need to start the backend in a SEPARATE terminal:
    echo.
    echo OPEN NEW TERMINAL and run:
    echo   cd c:\Users\anand\OneDrive\Documents\ScholARA-main
    echo   START_BACKEND.bat
    echo.
    echo OR manually:
    echo   venv\Scripts\activate
    echo   python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
    echo.
) else (
    echo.
    echo ✓ BACKEND IS RUNNING
    echo.
    echo Response from backend:
    echo.
    curl -s http://localhost:8000/health
    echo.
)

pause
