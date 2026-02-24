# Configuration file for Vinted scraper

# Website settings
VINTED_BASE_URL = "https://www.vinted.co.uk/"
VINTED_ITEMS_URL = "https://www.vinted.co.uk/member/items/favourite_list"

# Scraping settings
TARGET_SIZE = "S"
TARGET_POSTAGE = "£0.00"
ZERO_POSTAGE_SELECTOR = 'h3[data-testid="item-shipping-banner-price"]'
SIZE_SELECTOR = ".summary-max-lines-4"

# Wait times (in seconds) - increased for slow loading
PAGE_LOAD_TIMEOUT = 20
IMPLICIT_WAIT = 15
EXPLICIT_WAIT = 20
SCROLL_PAUSE_TIME = 1  # Reduced from 2 since we wait anyway

# Scraping settings
MAX_ITEMS = 100  # Search for up to 100 products from favorite list
HEADLESS_MODE = False  # Set to True to run browser in headless mode
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

# Output settings
OUTPUT_CSV = "data/vinted_zero_postage_items.csv"
OUTPUT_JSON = "data/vinted_zero_postage_items.json"

# Filters
FILTERS = {
    "size": TARGET_SIZE,
    "postage": TARGET_POSTAGE,
    "condition": None,  # Can be "Very good", "Good", "Acceptable", etc.
}
