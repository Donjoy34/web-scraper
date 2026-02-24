"""
Vinted Web Scraper - Finds products with zero postage and size S
This scraper uses Selenium to handle the slow-loading Vinted website
"""

import sys
import time
import csv
import json
from datetime import datetime
from typing import List, Dict
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup

# Add parent directory to path to import config
sys.path.insert(0, str(Path(__file__).parent.parent))
import config


class VintedScraper:
    """Scraper for finding Vinted items with zero postage and specific size"""
    
    def __init__(self, headless: bool = False):
        """Initialize the scraper with Chrome driver"""
        self.items = []
        self.driver = self._setup_driver(headless)
        self.visited_products_file = Path("data/visited_products.json")
        self.visited_products = self._load_visited_products()
        
    def _load_visited_products(self) -> set:
        """Load list of already visited product URLs"""
        if self.visited_products_file.exists():
            try:
                with open(self.visited_products_file, 'r') as f:
                    data = json.load(f)
                    visited = set(data.get("visited_urls", []))
                    print(f"✓ Loaded {len(visited)} previously visited products")
                    return visited
            except Exception as e:
                print(f"Warning: Could not load visited products: {e}")
        return set()
    
    def _save_visited_products(self):
        """Save visited product URLs to file"""
        try:
            self.visited_products_file.parent.mkdir(parents=True, exist_ok=True)
            with open(self.visited_products_file, 'w') as f:
                json.dump({"visited_urls": list(self.visited_products)}, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save visited products: {e}")
        
    def _setup_driver(self, headless: bool):
        """Setup Chrome WebDriver with appropriate options"""
        options = webdriver.ChromeOptions()
        
        if headless:
            options.add_argument("--headless")
        
        # Better user agent to avoid detection
        options.add_argument(f"user-agent={config.USER_AGENT}")
        
        # Anti-detection arguments
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Disable images to speed up loading
        prefs = {"profile.managed_default_content_settings.images": 2}
        options.add_experimental_option("prefs", prefs)
        
        try:
            # Try to auto-download chromedriver
            driver_path = ChromeDriverManager().install()
            service = Service(driver_path)
            driver = webdriver.Chrome(service=service, options=options)
        except Exception as e:
            print(f"[!] Error setting up chromedriver: {e}")
            print("\nTrying alternative approach...")
            
            # Fallback: try without specifying service path
            try:
                driver = webdriver.Chrome(options=options)
            except Exception as e2:
                print(f"[!] Failed to initialize Chrome driver: {e2}")
                print("\nPlease ensure:")
                print("  1. Chrome browser is installed")
                print("  2. You have admin rights")
                print("  3. Try updating Selenium: pip install --upgrade selenium webdriver-manager")
                raise
        
        # Mask webdriver
        driver.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {
            "source": """
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => false,
                });
            """
        })
        
        driver.set_page_load_timeout(config.PAGE_LOAD_TIMEOUT)
        driver.implicitly_wait(config.IMPLICIT_WAIT)
        
        return driver
    
    def get_page_source(self, url: str) -> str:
        """Fetch page source with proper wait times"""
        print(f"Loading {url}...")
        self.driver.get(url)
        
        # Wait for main content to load
        try:
            WebDriverWait(self.driver, config.EXPLICIT_WAIT).until(
                EC.presence_of_all_elements_located((By.CLASS_NAME, "web_ui__Cell__cell"))
            )
        except Exception as e:
            print(f"Warning: Could not wait for elements: {e}")
        
        # Additional wait for slow loading
        time.sleep(config.SCROLL_PAUSE_TIME)
        
        return self.driver.page_source
    
    def scroll_and_load(self, max_scrolls: int = 5):
        """Scroll page to load more items dynamically"""
        print("Scrolling to load more items...")
        
        for i in range(max_scrolls):
            # Scroll to bottom
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            
            print(f"Scroll {i+1}/{max_scrolls}...")
            time.sleep(config.SCROLL_PAUSE_TIME)
            
            # Check if we've loaded enough items
            items = self.driver.find_elements(By.CLASS_NAME, "web_ui__Cell__cell")
            print(f"Items loaded: {len(items)}")
            
            if len(items) >= config.MAX_ITEMS:
                break
    
    def parse_modal_details(self) -> Dict:
        """Parse item details from the opened modal"""
        page_source = self.driver.page_source
        soup = BeautifulSoup(page_source, 'html.parser')
        
        item_data = {
            "title": None,
            "price": None,
            "postage": None,
            "size": None,
            "condition": None,
            "brand": None,
            "url": self.driver.current_url,
            "scraped_at": datetime.now().isoformat()
        }
        
        try:
            # Extract title from modal
            title_elem = soup.find("h2", {"data-testid": "item-price-breakdown-price-cell--title"})
            if title_elem:
                item_data["title"] = title_elem.get_text(strip=True)
            
            # Extract price from modal
            price_elem = soup.find("div", {"data-testid": "item-price-breakdown-price-cell--content"})
            if price_elem:
                price = price_elem.find("div", {"class": "web_ui__Text__title"})
                if price:
                    item_data["price"] = price.get_text(strip=True)
            
            # Extract postage from modal - "from £X.XX"
            postage_elem = soup.find("div", {"data-testid": "item-price-breakdown-shipping-note--content"})
            if postage_elem:
                postage_text = postage_elem.find("div", {"class": "web_ui__Text__title"})
                if postage_text:
                    item_data["postage"] = postage_text.get_text(strip=True)
            
            # Also check for shipping discount badge (from favorite list)
            discount_badge = soup.find("div", {"data-testid": "shipping-discount-badge--content"})
            if discount_badge:
                discount_text = discount_badge.get_text(strip=True)
                item_data["postage_discount"] = discount_text
                print(f"  → Discount: {discount_text}")
        
        except Exception as e:
            print(f"Error parsing modal: {e}")
        
        return item_data
    
    def parse_item_details(self, item_html: str, item_url: str = None) -> Dict:
        """Parse individual item details from HTML"""
        soup = BeautifulSoup(item_html, 'html.parser')
        
        item_data = {
            "title": None,
            "price": None,
            "postage": None,
            "size": None,
            "condition": None,
            "brand": None,
            "url": item_url,
            "scraped_at": datetime.now().isoformat()
        }
        
        # Extract title
        title_elem = soup.find("p", {"data-testid": "item-title"})
        if title_elem:
            item_data["title"] = title_elem.get_text(strip=True)
        
        # Extract price
        price_elem = soup.find("p", {"data-testid": "item-price"})
        if price_elem:
            item_data["price"] = price_elem.get_text(strip=True)
        
        # Extract postage
        postage_elem = soup.find("h3", {"data-testid": "item-shipping-banner-price"})
        if postage_elem:
            postage_text = postage_elem.get_text(strip=True)
            item_data["postage"] = postage_text
        
        # Extract size, condition, and brand from summary
        summary = soup.find("div", {"class": "summary-max-lines-4"})
        if summary:
            spans = summary.find_all("span", {"class": "web_ui__Text__text"})
            if spans:
                # First span should be size
                item_data["size"] = spans[0].get_text(strip=True)
                
                # Look for condition (usually after size)
                for j, span in enumerate(spans):
                    text = span.get_text(strip=True)
                    if text in ["Very good", "Good", "Acceptable", "Fair", "Poor"]:
                        item_data["condition"] = text
                        break
            
            # Try to find brand in link
            brand_link = summary.find("a", href=True)
            if brand_link:
                item_data["brand"] = brand_link.get_text(strip=True)
        
        return item_data
    
    def scrape_items(self, url: str = None) -> List[Dict]:
        """Main scraping method - clicks each item to get postage info"""
        if url is None:
            url = config.VINTED_ITEMS_URL
        
        try:
            # Get page source
            print(f"Loading {url}...")
            self.driver.get(url)
            
            # Wait longer for page to load
            print("Waiting for page to load (this may take a moment)...")
            time.sleep(5)
            
            # Check current URL and page source
            current_url = self.driver.current_url
            page_source = self.driver.page_source
            
            print(f"Current URL: {current_url}")
            
            # Check if we got a 400 error page
            if "400" in page_source or "error" in page_source.lower():
                print("\n[!] Got an error page from Vinted")
                print("[!] This usually means:")
                print("    - You need to login first")
                print("    - The URL requires authentication")
                print("\n[!] SOLUTION: Please:")
                print("    1. Manually open this link in a browser: " + url)
                print("    2. Login to your Vinted account")
                print("    3. Make sure the page loads successfully")
                print("    4. Then come back and run this script again")
                print("\n[!] The script will now open Vinted in the browser for you (60 seconds)...")
                time.sleep(5)
                
                # Open Vinted home page for manual login
                self.driver.get("https://www.vinted.co.uk/")
                print("[*] Browser opened to Vinted home page")
                print("[*] Please login and navigate to your favorites")
                print("[*] Waiting 120 seconds for you to complete login...")
                time.sleep(120)
                
                # Try to load the URL again after manual login
                print("[*] Attempting to load your favorites again...")
                self.driver.get(url)
                time.sleep(5)
                page_source = self.driver.page_source
            
            # Wait for items to appear
            print("Looking for items...")
            try:
                WebDriverWait(self.driver, config.EXPLICIT_WAIT).until(
                    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a[href*='/items/']"))
                )
            except Exception as e:
                print(f"Warning: Could not wait for item links: {e}")
                print("Continuing anyway...")
            
            time.sleep(config.SCROLL_PAUSE_TIME)
            
            # Scroll to load more items
            self.scroll_and_load()
            
            # Get all item links
            item_links = self.driver.find_elements(By.CSS_SELECTOR, "a[href*='/items/']")
            item_count = len(item_links)
            print(f"Found {item_count} items to check")
            
            if item_count == 0:
                print("[!] No items found. The page may not have loaded correctly.")
                print("[!] Try running the script again or check your internet connection.")
                return self.items
            
            # Store URLs before clicking (since DOM changes when we click)
            item_urls = []
            for link in item_links[:config.MAX_ITEMS]:
                href = link.get_attribute("href")
                if href and "/items/" in href:
                    item_urls.append(href)
            
            print(f"Processing {len(item_urls)} items...")
            
            # Process each item
            for idx, item_url in enumerate(item_urls, 1):
                try:
                    # Skip if already visited
                    if item_url in self.visited_products:
                        print(f"[{idx}/{len(item_urls)}] Skipping (already visited)")
                        continue
                    
                    print(f"\n[{idx}/{len(item_urls)}] Opening item...")
                    
                    # Open item in new window to avoid losing the list
                    self.driver.execute_script(f"window.open('{item_url}', '_blank');")
                    
                    # Switch to new window
                    self.driver.switch_to.window(self.driver.window_handles[-1])
                    
                    # Wait for modal/page to load
                    time.sleep(config.SCROLL_PAUSE_TIME + 1)
                    
                    # Parse the item details from modal
                    item_data = self.parse_modal_details()
                    
                    # Mark as visited
                    self.visited_products.add(item_url)
                    
                    # Check if it has zero postage OR -100% discount
                    has_free_postage = False
                    
                    if item_data.get("postage") and "£0.00" in item_data["postage"]:
                        has_free_postage = True
                        print(f"✓ Contains £0.00 postage")
                    
                    if item_data.get("postage_discount") and "-100%" in item_data["postage_discount"]:
                        has_free_postage = True
                        print(f"✓ Contains -100% postage discount")
                    
                    if has_free_postage:
                        self.items.append(item_data)
                        print(f"✓ Found free-postage item: {item_data.get('title', 'Unknown')[:50]} - {item_data.get('price')}")
                    else:
                        postage_str = item_data.get("postage", "Unknown")
                        discount_str = item_data.get("postage_discount", "None")
                        print(f"✗ Postage: {postage_str} | Discount: {discount_str}")
                    
                    # Close the opened tab
                    self.driver.close()
                    
                    # Switch back to main window
                    self.driver.switch_to.window(self.driver.window_handles[0])
                    
                    # Add random delay to avoid detection
                    time.sleep(0.5)
                    
                except Exception as e:
                    print(f"Error processing item {idx}: {e}")
                    # Close any extra windows
                    try:
                        if len(self.driver.window_handles) > 1:
                            self.driver.close()
                            self.driver.switch_to.window(self.driver.window_handles[0])
                    except:
                        pass
                    continue
            
            print(f"\n{'='*50}")
            print(f"Total items with zero postage: {len(self.items)}")
            print(f"Total unique products checked: {len(self.visited_products)}")
            print(f"{'='*50}")
            
            # Save visited products for next run
            self._save_visited_products()
            
            return self.items
            
        except Exception as e:
            print(f"Error during scraping: {e}")
            import traceback
            traceback.print_exc()
            return self.items
        finally:
            # Save visited products before closing
            self._save_visited_products()
            self.close()
    
    def save_to_csv(self, filepath: str = None):
        """Save scraped items to CSV"""
        if filepath is None:
            filepath = config.OUTPUT_CSV
        
        if not self.items:
            print("No items to save")
            return
        
        # Create data directory if it doesn't exist
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        
        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = list(self.items[0].keys())
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                writer.writerows(self.items)
            
            print(f"✓ Saved {len(self.items)} items to {filepath}")
        except Exception as e:
            print(f"Error saving to CSV: {e}")
    
    def save_to_json(self, filepath: str = None):
        """Save scraped items to JSON"""
        if filepath is None:
            filepath = config.OUTPUT_JSON
        
        if not self.items:
            print("No items to save")
            return
        
        # Create data directory if it doesn't exist
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as jsonfile:
                json.dump(self.items, jsonfile, indent=2, ensure_ascii=False)
            
            print(f"✓ Saved {len(self.items)} items to {filepath}")
        except Exception as e:
            print(f"Error saving to JSON: {e}")
    
    def close(self):
        """Close the WebDriver"""
        if self.driver:
            self.driver.quit()
            print("Driver closed")


def main():
    """Main function to run the scraper"""
    print("=" * 50)
    print("Vinted Zero Postage Scraper")
    print("=" * 50)
    print(f"Looking for items with:")
    print(f"  - Postage: {config.TARGET_POSTAGE}")
    print(f"  - Max items to check: {config.MAX_ITEMS}")
    print(f"\nNote: Already visited products will be skipped")
    print("=" * 50)
    
    # Create scraper instance
    scraper = VintedScraper(headless=config.HEADLESS_MODE)
    
    try:
        # Scrape items
        items = scraper.scrape_items()
        
        # Save results
        if items:
            scraper.save_to_csv()
            scraper.save_to_json()
            
            print("\n" + "=" * 50)
            print(f"✓ Scraping complete! Found {len(items)} items")
            print("=" * 50)
        else:
            print("No items found matching the criteria")
    
    except KeyboardInterrupt:
        print("\n[!] Scraping interrupted by user")
    except Exception as e:
        print(f"[!] Unexpected error: {e}")
    finally:
        scraper.close()


if __name__ == "__main__":
    main()
