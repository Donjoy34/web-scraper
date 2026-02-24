# Vinted Scraper Launcher (PowerShell)
# This script runs the scraper using the correct Python version

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "Vinted Zero Postage Scraper" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Running with Python 3.13..." -ForegroundColor Yellow
Write-Host "This may take 3-5 minutes (website loads slowly)" -ForegroundColor Yellow
Write-Host ""

& C:/Users/donjo/AppData/Local/Microsoft/WindowsApps/python3.13.exe src/vinted_scraper.py

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "================================================" -ForegroundColor Green
    Write-Host "Scraping complete!" -ForegroundColor Green
    Write-Host "Check the data/ folder for results:" -ForegroundColor Green
    Write-Host "  - vinted_zero_postage_items.csv" -ForegroundColor Green
    Write-Host "  - vinted_zero_postage_items.json" -ForegroundColor Green
    Write-Host "================================================" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "[!] Error occurred. Check messages above." -ForegroundColor Red
}

Read-Host "Press Enter to exit"
