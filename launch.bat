@echo off
title SecureVault - Launching All Components
echo Starting SecureVault DLP System...
echo.

REM Launch main.py in a new command window
start cmd /k "python main.py"

REM Wait 2 seconds for logs and backend to initialize
timeout /t 2 >nul

REM Launch Flask Dashboard in another command window
cd app\dashboard
start cmd /k "python app.py"

REM Open the dashboard in the default browser
start http://127.0.0.1:5000

echo.
echo All systems launched. Monitor logs above.
pause
