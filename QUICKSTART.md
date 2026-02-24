# Quick Start Guide - Vinted Scraper

## ✓ Setup Complete!

Your Vinted web scraper project is ready to use. Here's how to get started:

## Run the Scraper

### Quick Start (Windows)

**Option 1: Double-click the launcher**
1. Double-click `run_scraper.bat` (batch file) or `run_scraper.ps1` (PowerShell)
2. Wait 3-5 minutes for scraping to complete
3. Check `data/` folder for results

**Option 2: PowerShell Command**
```powershell
C:/Users/donjo/AppData/Local/Microsoft/WindowsApps/python3.13.exe src/vinted_scraper.py
```

**Option 3: Terminal**
```bash
# Navigate to the project directory
cd path/to/vinted_scraper

# Run with Python 3.13
C:/Users/donjo/AppData/Local/Microsoft/WindowsApps/python3.13.exe src/vinted_scraper.py
```

⚠️ **Important**: Use `python3.13.exe` NOT `python` - the packages are installed for Python 3.13

## What It Does

The scraper will:
1. Open Chrome browser (visible by default)
2. Navigate to Vinted.co.uk
3. Wait for pages to load (with generous timeouts for the slow site)
4. Scroll to load more items dynamically
5. Extract items with **zero postage** and **size S**
6. Save results to two formats:
   - `data/vinted_zero_postage_items.csv` (spreadsheet format)
   - `data/vinted_zero_postage_items.json` (JSON format)

## Customize Your Search

Edit `config.py` to change:

```python
# Change target size
TARGET_SIZE = "M"  # or XS, L, XL, etc.

# Change max items to scrape
MAX_ITEMS = 200

# Run in background (no visible browser)
HEADLESS_MODE = True

# Wait times if site is very slow
EXPLICIT_WAIT = 30  # Increase to 30 seconds
SCROLL_PAUSE_TIME = 3  # Increase to 3 seconds
```

## Expected Output

The scraper will save items like this in CSV format:

| title | price | postage | size | condition | brand | url | scraped_at |
|-------|-------|---------|------|-----------|-------|-----|-----------|
| Adidas T-Shirt | £8.50 | from £0.00 | S | Very good | adidas | [url] | 2026-02-24T... |

## Troubleshooting

**"Chrome not found"**
- Install Chrome browser from google.com/chrome

**"No items found"**
- The HTML structure might have changed
- Run with `HEADLESS_MODE = False` to see the browser
- Manually check if Vinted still has items with zero postage

**"Script is very slow"**
- This is normal - Vinted loads slowly
- The default waits are set high to handle this
- You can reduce `EXPLICIT_WAIT` or `SCROLL_PAUSE_TIME` if needed

**"Memory issues"**
- Reduce `MAX_ITEMS` in config.py
- Reduce `SCROLL_PAUSE_TIME` to scroll less

## Project Files

```
vinted_scraper/
├── src/vinted_scraper.py      ← Main scraper (run this!)
├── config.py                  ← Settings (edit to customize)
├── test_setup.py              ← Setup verification
├── requirements.txt           ← Dependencies
├── README.md                  ← Full documentation
├── data/                      ← Results saved here
│   ├── vinted_zero_postage_items.csv
│   └── vinted_zero_postage_items.json
└── .gitignore                 ← Git ignore rules
```

## Tips

1. **First run**: Use `HEADLESS_MODE = False` to see what's happening
2. **Slow network**: Increase `EXPLICIT_WAIT` or `SCROLL_PAUSE_TIME`
3. **Large datasets**: Split into multiple runs with size filters
4. **Error handling**: Check the terminal output for detailed error messages

## Next Steps

1. Review `config.py` and adjust settings for your needs
2. Run `python src/vinted_scraper.py`
3. Check the `data/` folder for your results
4. Open the CSV in Excel or your favorite spreadsheet tool

---

Happy scraping! 🚀

For more details, see README.md
