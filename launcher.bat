@echo off
REM Run bot dengan menu interaktif

color 0A
title Toggle VPN Airdrop Bot Launcher

:menu
cls
echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║   Toggle VPN Airdrop Bot - Interactive Launcher       ║
echo ╚════════════════════════════════════════════════════════╝
echo.
echo 1. Run Bot (Standard Settings: 3 threads, 10 codes)
echo 2. Run Bot (Fast Mode: 5 threads, 50 codes)
echo 3. Run Bot (Power Mode: 8 threads, 100 codes)
echo 4. Run Advanced Bot (Anti-Detection: 4 threads, 20 codes)
echo 5. Run Dashboard (Live Monitor)
echo 6. View Statistics
echo 7. Clean Duplicates
echo 8. Export to JSON
echo 9. Settings/Config
echo 0. Exit
echo.
set /p choice="Pilih option (0-9): "

if "%choice%"=="1" goto runbot1
if "%choice%"=="2" goto runbot2
if "%choice%"=="3" goto runbot3
if "%choice%"=="4" goto runbot4
if "%choice%"=="5" goto dashboard
if "%choice%"=="6" goto stats
if "%choice%"=="7" goto duplicates
if "%choice%"=="8" goto json
if "%choice%"=="9" goto settings
if "%choice%"=="0" exit /b 0

echo Invalid option!
timeout /t 2 /nobreak
goto menu

:runbot1
cls
echo Running bot (Standard: 3 threads, 10 codes)...
echo.
python bot_toggle.py
pause
goto menu

:runbot2
cls
echo Running bot (Fast: 5 threads, 50 codes)...
echo.
REM Jalankan dengan custom config
(
echo import sys
echo sys.path.insert(0, '.')
echo from bot_toggle import ToggleCodeClaimer
echo bot = ToggleCodeClaimer(headless=True)
echo bot.run(num_threads=5, total_codes=50)
) > temp_run.py
python temp_run.py
del temp_run.py
pause
goto menu

:runbot3
cls
echo Running bot (Power: 8 threads, 100 codes)...
echo.
(
echo import sys
echo sys.path.insert(0, '.')
echo from bot_toggle import ToggleCodeClaimer
echo bot = ToggleCodeClaimer(headless=True)
echo bot.run(num_threads=8, total_codes=100)
) > temp_run.py
python temp_run.py
del temp_run.py
pause
goto menu

:runbot4
cls
echo Running Advanced Bot (Anti-Detection)...
echo.
python advanced_bot.py
pause
goto menu

:dashboard
cls
echo Running Live Dashboard (refresh every 5 seconds)...
echo Press Ctrl+C to stop
echo.
timeout /t 1 /nobreak
python dashboard.py live 5
pause
goto menu

:stats
cls
python -c "from utils import CodeManager; CodeManager.print_stats()"
pause
goto menu

:duplicates
cls
echo Cleaning duplicate codes...
python -c "from utils import CodeManager; CodeManager.clean_duplicates()"
echo.
pause
goto menu

:json
cls
echo Exporting to JSON...
python -c "from utils import CodeManager; CodeManager.export_to_json()"
echo Done! Check toggle_codes.json
echo.
pause
goto menu

:settings
cls
echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║   Configuration Guide                                  ║
echo ╚════════════════════════════════════════════════════════╝
echo.
echo CONFIGURATION FILES:
echo - bot_toggle.py     = Main bot script
echo - advanced_bot.py   = Advanced bot (anti-detection)
echo - config.py         = Configuration settings
echo - utils.py          = Utility functions
echo.
echo TO CUSTOMIZE:
echo 1. Open bot_toggle.py with a text editor
echo 2. Find the "if __name__ == '__main__':" section at bottom
echo 3. Modify these values:
echo    - num_threads = 3       (change to desired thread count)
echo    - total_codes = 10      (change to desired code count)
echo    - headless = True       (set to False to see browser)
echo 4. Save and run again
echo.
echo RECOMMENDED SETTINGS:
echo - Slow/Safe:     num_threads = 2,  total_codes = 10
echo - Balanced:      num_threads = 4,  total_codes = 50
echo - Fast:          num_threads = 6,  total_codes = 100
echo - Maximum:       num_threads = 8,  total_codes = 200
echo.
echo TIPS:
echo - Check bot_toggle.log for detailed logging
echo - Start with lower thread count, increase if stable
echo - Use headless=True for faster execution
echo - Monitor RAM usage with Task Manager
echo.
echo Press any key to return to menu...
pause >nul
goto menu

:end
exit /b 0
