@echo off
REM SCHOLARA - SIMPLE STARTUP GUIDE
REM This shows exactly what to do

cls
echo.
echo ============================================
echo    ScholARA - Connection Fix
echo ============================================
echo.
echo CURRENT STATUS:
echo   ✓ Frontend: http://localhost:5173 (WORKING)
echo   ✗ Backend: http://localhost:8000 (NOT RUNNING)
echo.
echo ============================================
echo   WHAT TO DO:
echo ============================================
echo.
echo Step 1: OPEN A NEW TERMINAL WINDOW
echo   Press: Windows Key + R
echo   Type: cmd
echo   Click OK
echo.
echo Step 2: In the NEW terminal, paste this:
echo.
echo   cd c:\Users\anand\OneDrive\Documents\ScholARA-main && START_BACKEND.bat
echo.
echo Step 3: WAIT for message:
echo   "Uvicorn running on http://0.0.0.0:8000"
echo.
echo Step 4: KEEP THAT TERMINAL OPEN
echo   (Don't close it - backend runs there)
echo.
echo Step 5: Go back to browser
echo   Refresh: http://localhost:5173
echo.
echo The frontend should now connect to the backend!
echo.
echo ============================================
echo.
pause
