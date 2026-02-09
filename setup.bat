@echo off
echo ==========================================
echo      AI GitHub Analyst - Setup Script
echo ==========================================

if not exist .venv (
    echo Creating virtual environment in .venv...
    python -m venv .venv
) else (
    echo Virtual environment already exists.
)

echo.
echo Activating virtual environment...
call .venv\Scripts\activate

echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Setup Complete! 
echo Please edit the .env file with your API keys.
echo Then run 'run.bat' to start the application.
pause
