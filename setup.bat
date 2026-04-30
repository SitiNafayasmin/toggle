@echo off
REM Setup script untuk Toggle Bot

echo.
echo ╔════════════════════════════════════════╗
echo ║     Toggle Bot Setup Script            ║
echo ╚════════════════════════════════════════╝
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python tidak terinstall!
    echo Please install Python 3.8+ dari https://www.python.org
    pause
    exit /b 1
)

echo ✓ Python terinstall

REM Install dependencies
echo.
echo Installing dependencies...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo ❌ Error installing dependencies
    pause
    exit /b 1
)

echo ✓ Dependencies installed

REM Install Playwright browsers
echo.
echo Installing Playwright browsers...
playwright install chromium

if %errorlevel% neq 0 (
    echo ⚠️  Warning: Playwright installation incomplete
) else (
    echo ✓ Playwright browsers installed
)

echo.
echo ╔════════════════════════════════════════╗
echo ║     ✓ Setup Complete!                  ║
echo ╚════════════════════════════════════════╝
echo.
echo Untuk menjalankan bot:
echo   python bot_toggle.py
echo.
echo Untuk advanced features:
echo   python advanced_bot.py
echo.
pause
