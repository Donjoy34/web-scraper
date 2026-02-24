@echo off
REM Vinted Scraper Launcher
REM This script runs the scraper using the correct Python version

cd /d "%~dp0"
echo ================================================
echo Vinted Zero Postage Scraper
echo ================================================
echo.
echo Running with Python 3.13...
echo This may take 3-5 minutes (website loads slowly)
echo.

C:/Users/donjo/AppData/Local/Microsoft/WindowsApps/python3.13.exe src/vinted_scraper.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ================================================
    echo Scraping complete!
    echo Check the data/ folder for results:
    echo   - vinted_zero_postage_items.csv
    echo   - vinted_zero_postage_items.json
    echo ================================================
) else (
    echo.
    echo [!] Error occurred. Check messages above.
)

pause
