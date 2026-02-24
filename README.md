# Vinted Zero Postage Scraper

A Python-based web scraper that finds items on Vinted.co.uk with zero postage costs and size S.

## Features

- **Selenium-based scraping** - Handles JavaScript-rendered content and slow-loading pages
- **Intelligent waits** - Includes explicit waits and scroll-based loading for dynamic content
- **Size and postage filtering** - Automatically filters for size "S" and "£0.00" postage
- **Multiple export formats** - Saves results to both CSV and JSON
- **Error handling** - Graceful error handling and detailed logging

## Requirements

- Python 3.8+
- Chrome browser (for Selenium WebDriver)
- Internet connection

## Installation

1. Clone or download this project
2. Navigate to the project directory
3. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

Run the scraper with default settings:
```bash
python src/vinted_scraper.py
```

### Configuration

Edit `config.py` to customize:
- **TARGET_SIZE**: Change from "S" to other sizes (XS, M, L, XL, etc.)
- **TARGET_POSTAGE**: Currently set to "£0.00" for free postage
- **PAGE_LOAD_TIMEOUT**: Increase if pages load very slowly
- **EXPLICIT_WAIT**: Wait time for elements to appear (in seconds)
- **SCROLL_PAUSE_TIME**: Pause duration between scrolls
- **MAX_ITEMS**: Maximum number of items to process
- **HEADLESS_MODE**: Set to `True` to run browser in background

### Output Files

Results are saved in the `data/` directory:
- **vinted_zero_postage_items.csv** - Comma-separated values format
- **vinted_zero_postage_items.json** - JSON format with full metadata

## Scraped Data

Each item includes:
- Title
- Price
- Postage cost
- Size
- Condition (Very good, Good, etc.)
- Brand
- URL
- Timestamp

## Important Notes

⚠️ **Website Slow Loading**:
- The Vinted website loads dynamically and can be slow
- Default wait times are set to 20 seconds
- Adjust `EXPLICIT_WAIT` and `SCROLL_PAUSE_TIME` if needed
- Headless mode may load slower - set `HEADLESS_MODE = False` to see progress

⚠️ **Terms of Service**:
- Always check the website's robots.txt and terms of service
- Use responsibly and respect rate limits
- Add delays between requests if scraping multiple pages
- Consider the website's server load

## Troubleshooting

### "Chrome driver not found"
- The script automatically downloads the Chrome driver via `webdriver-manager`
- Ensure you have Chrome browser installed

### "Elements not loading"
- Increase `EXPLICIT_WAIT` value in config.py
- Increase `SCROLL_PAUSE_TIME` value
- Set `HEADLESS_MODE = False` to see what's happening

### "No items found"
- Check if the HTML structure has changed on Vinted
- Verify your internet connection
- Try running with `HEADLESS_MODE = False` to visually inspect

### Script closes immediately
- Run from terminal to see error messages
- Check that all dependencies are installed: `pip install -r requirements.txt`

## Project Structure

```
vinted_scraper/
├── src/
│   └── vinted_scraper.py    # Main scraper script
├── data/                    # Output directory (created automatically)
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## License

This project is provided as-is for educational purposes.

## Author

Created for finding zero-postage items on Vinted UK

---

**Last Updated**: February 24, 2026
