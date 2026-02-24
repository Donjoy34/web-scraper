# GitHub Copilot Instructions for Vinted Scraper Project

This is a Python-based web scraping project designed to find zero-postage items on Vinted.co.uk.

## Project Overview

- **Purpose**: Scrape Vinted listings for items with zero postage and size S
- **Technology Stack**: Python 3.8+, Selenium, BeautifulSoup4, Pandas
- **Main Entry Point**: `src/vinted_scraper.py`
- **Configuration**: `config.py`

## Key Files and Directories

- `src/vinted_scraper.py` - Main scraper with VintedScraper class
- `src/analyze_data.py` - Data analysis and filtering utilities
- `config.py` - Configuration settings for timeouts, filters, etc.
- `data/` - Output directory for CSV and JSON results
- `test_setup.py` - Dependency verification script
- `requirements.txt` - Python package dependencies

## Common Tasks

### Running the Scraper
```bash
python src/vinted_scraper.py
```

### Analyzing Results
```bash
python src/analyze_data.py
```

### Verifying Setup
```bash
python test_setup.py
```

## Development Guidelines

1. **Stay within scope**: Focus on Vinted scraping functionality
2. **Respect limitations**: Website is slow - use adequate wait times
3. **Handle errors gracefully**: Use try-catch blocks for parsing
4. **Export data**: Support both CSV and JSON formats
5. **Document changes**: Update QUICKSTART.md for user-facing changes

## Important Configuration Parameters

- `TARGET_SIZE`: Size to filter (default: "S")
- `TARGET_POSTAGE`: Postage cost (default: "£0.00")
- `PAGE_LOAD_TIMEOUT`: Max wait for page load (20 seconds)
- `EXPLICIT_WAIT`: Wait for specific elements (15-20 seconds)
- `HEADLESS_MODE`: Run browser in background (default: False)

## Testing

Verify all dependencies are installed before scraping:
```bash
python test_setup.py
```

Expected output shows all packages installed and config loaded successfully.

## Support and Documentation

- `README.md` - Full documentation
- `QUICKSTART.md` - Quick start guide
- Terminal output - Detailed logging during scraping
