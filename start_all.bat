@echo off
title SkillMap AI - Starting Full-Stack Application
echo ========================================================
echo          Starting SkillMap AI Application
echo ========================================================
echo.

echo [1/3] Checking demo database...
cd backend
python seed_data.py
if errorlevel 1 (
    echo Database seeding failed.
)

echo.
echo [2/3] Starting SkillMap AI Server on http://localhost:8000 ...
start "SkillMap AI Server" cmd /k "python run.py"

echo.
echo [3/3] Opening browser at http://localhost:8000 ...
timeout /t 3 >nul
start http://localhost:8000

echo.
echo ========================================================
echo SkillMap AI is now LIVE at http://localhost:8000 !
echo API Documentation is at http://localhost:8000/docs
echo.
echo Pre-seeded Demo Accounts:
echo    Email: demo@skillmap.ai  ^| Password: demo1234 (AI/ML)
echo    Email: demo2@skillmap.ai ^| Password: demo1234 (Full Stack)
echo ========================================================
pause
