"""
Utility script for analyzing and filtering scraped Vinted data
Run this AFTER scraping to analyze the collected data
"""

import json
import csv
from pathlib import Path
from typing import List, Dict
from collections import Counter

import pandas as pd


class VintedDataAnalyzer:
    """Analyze and filter scraped Vinted data"""
    
    def __init__(self, csv_file: str = "data/vinted_zero_postage_items.csv"):
        self.csv_file = csv_file
        self.items = []
        self.df = None
        
    def load_csv(self) -> bool:
        """Load data from CSV file"""
        if not Path(self.csv_file).exists():
            print(f"[!] File not found: {self.csv_file}")
            print("Run the scraper first: python src/vinted_scraper.py")
            return False
        
        try:
            self.df = pd.read_csv(self.csv_file)
            self.items = self.df.to_dict('records')
            print(f"✓ Loaded {len(self.items)} items from {self.csv_file}")
            return True
        except Exception as e:
            print(f"[!] Error loading CSV: {e}")
            return False
    
    def summary(self):
        """Print summary statistics"""
        if not self.items:
            print("[!] No data loaded")
            return
        
        print("\n" + "=" * 60)
        print("SUMMARY STATISTICS")
        print("=" * 60)
        
        print(f"\nTotal items: {len(self.items)}")
        
        # Price statistics
        prices = []
        for item in self.items:
            try:
                price_str = str(item.get('price', '£0')).replace('£', '').strip()
                if price_str:
                    prices.append(float(price_str))
            except:
                pass
        
        if prices:
            print(f"\nPrice Statistics:")
            print(f"  - Average: £{sum(prices)/len(prices):.2f}")
            print(f"  - Min: £{min(prices):.2f}")
            print(f"  - Max: £{max(prices):.2f}")
        
        # Brand distribution
        brands = Counter(item.get('brand', 'Unknown') for item in self.items)
        print(f"\nTop Brands:")
        for brand, count in brands.most_common(5):
            print(f"  - {brand}: {count} items")
        
        # Condition distribution
        conditions = Counter(item.get('condition', 'Unknown') for item in self.items)
        print(f"\nCondition Distribution:")
        for condition, count in conditions.most_common():
            print(f"  - {condition}: {count} items")
        
        print("\n" + "=" * 60)
    
    def filter_by_price(self, min_price: float = None, max_price: float = None) -> List[Dict]:
        """Filter items by price range"""
        filtered = []
        
        for item in self.items:
            try:
                price_str = str(item.get('price', '£0')).replace('£', '').strip()
                if not price_str:
                    continue
                    
                price = float(price_str)
                
                if min_price is not None and price < min_price:
                    continue
                if max_price is not None and price > max_price:
                    continue
                
                filtered.append(item)
            except:
                continue
        
        return filtered
    
    def filter_by_brand(self, brand: str) -> List[Dict]:
        """Filter items by brand"""
        return [item for item in self.items 
                if str(item.get('brand', '')).lower() == brand.lower()]
    
    def filter_by_condition(self, condition: str) -> List[Dict]:
        """Filter items by condition"""
        return [item for item in self.items 
                if item.get('condition', '') == condition]
    
    def export_filtered(self, filtered_items: List[Dict], output_file: str):
        """Export filtered items to CSV"""
        if not filtered_items:
            print("[!] No items to export")
            return
        
        try:
            output_path = Path(output_file)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=filtered_items[0].keys())
                writer.writeheader()
                writer.writerows(filtered_items)
            
            print(f"✓ Saved {len(filtered_items)} items to {output_file}")
        except Exception as e:
            print(f"[!] Error saving file: {e}")
    
    def show_items(self, items: List[Dict] = None, limit: int = 10):
        """Display items in formatted table"""
        if items is None:
            items = self.items
        
        if not items:
            print("[!] No items to display")
            return
        
        print("\n" + "=" * 120)
        print(f"Showing {min(limit, len(items))} of {len(items)} items")
        print("=" * 120)
        
        for i, item in enumerate(items[:limit], 1):
            print(f"\n{i}. {item.get('title', 'Unknown')[:50]}")
            print(f"   Price: {item.get('price', 'N/A')}")
            print(f"   Brand: {item.get('brand', 'N/A')}")
            print(f"   Condition: {item.get('condition', 'N/A')}")
            print(f"   Size: {item.get('size', 'N/A')}")


def main():
    """Interactive analysis menu"""
    
    print("=" * 60)
    print("Vinted Data Analyzer")
    print("=" * 60)
    
    analyzer = VintedDataAnalyzer()
    
    if not analyzer.load_csv():
        return
    
    while True:
        print("\n" + "-" * 60)
        print("Options:")
        print("  1. Show summary statistics")
        print("  2. Display top items")
        print("  3. Filter by price range")
        print("  4. Filter by brand")
        print("  5. Filter by condition")
        print("  6. Exit")
        print("-" * 60)
        
        choice = input("\nEnter option (1-6): ").strip()
        
        if choice == "1":
            analyzer.summary()
        
        elif choice == "2":
            limit = input("How many items to show? (default: 10): ").strip()
            limit = int(limit) if limit.isdigit() else 10
            analyzer.show_items(limit=limit)
        
        elif choice == "3":
            try:
                min_p = input("Min price (e.g., 5): ").strip()
                max_p = input("Max price (e.g., 20): ").strip()
                
                min_price = float(min_p) if min_p else None
                max_price = float(max_p) if max_p else None
                
                filtered = analyzer.filter_by_price(min_price, max_price)
                print(f"\n✓ Found {len(filtered)} items")
                analyzer.show_items(filtered, limit=10)
                
                save = input("\nSave to file? (y/n): ").strip().lower()
                if save == 'y':
                    analyzer.export_filtered(filtered, f"data/filtered_price_{min_p}_{max_p}.csv")
            except ValueError:
                print("[!] Invalid price format")
        
        elif choice == "4":
            brand = input("Enter brand name: ").strip()
            filtered = analyzer.filter_by_brand(brand)
            print(f"\n✓ Found {len(filtered)} items by {brand}")
            analyzer.show_items(filtered, limit=10)
            
            save = input("\nSave to file? (y/n): ").strip().lower()
            if save == 'y':
                analyzer.export_filtered(filtered, f"data/filtered_brand_{brand}.csv")
        
        elif choice == "5":
            print("\nAvailable conditions:")
            conditions = set(item.get('condition', 'Unknown') for item in analyzer.items)
            for cond in sorted(conditions):
                print(f"  - {cond}")
            
            condition = input("\nEnter condition: ").strip()
            filtered = analyzer.filter_by_condition(condition)
            print(f"\n✓ Found {len(filtered)} items with condition: {condition}")
            analyzer.show_items(filtered, limit=10)
            
            save = input("\nSave to file? (y/n): ").strip().lower()
            if save == 'y':
                analyzer.export_filtered(filtered, f"data/filtered_condition_{condition}.csv")
        
        elif choice == "6":
            print("\nGoodbye!")
            break
        
        else:
            print("[!] Invalid option")


if __name__ == "__main__":
    main()
