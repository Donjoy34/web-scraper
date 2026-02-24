"""
Quick test to verify all dependencies are installed correctly
"""

import sys
from pathlib import Path

def test_imports():
    """Test if all required packages can be imported"""
    
    packages = {
        'selenium': 'Selenium WebDriver',
        'bs4': 'BeautifulSoup4',
        'requests': 'Requests',
        'dotenv': 'python-dotenv',
        'pandas': 'Pandas',
        'lxml': 'LXML',
        'webdriver_manager': 'WebDriver Manager',
    }
    
    print("Testing imports...")
    print("=" * 50)
    
    failed = []
    for package, name in packages.items():
        try:
            __import__(package)
            print(f"✓ {name} ({package})")
        except ImportError as e:
            print(f"✗ {name} ({package}) - {e}")
            failed.append(package)
    
    print("=" * 50)
    
    if failed:
        print(f"\n[!] Missing packages: {', '.join(failed)}")
        print("Install them with: pip install -r requirements.txt")
        return False
    else:
        print("\n✓ All dependencies installed successfully!")
        return True

def test_config():
    """Test if config can be imported"""
    print("\nTesting config file...")
    print("=" * 50)
    
    try:
        # Add parent directory to path
        project_root = Path(__file__).parent.parent
        sys.path.insert(0, str(project_root))
        
        import config
        print(f"✓ Config loaded")
        print(f"  - Base URL: {config.VINTED_BASE_URL}")
        print(f"  - Target Size: {config.TARGET_SIZE}")
        print(f"  - Target Postage: {config.TARGET_POSTAGE}")
        print(f"  - Page Load Timeout: {config.PAGE_LOAD_TIMEOUT}s")
        print(f"  - Max Items: {config.MAX_ITEMS}")
        print(f"  - Headless Mode: {config.HEADLESS_MODE}")
        print("=" * 50)
        return True
    except Exception as e:
        print(f"✗ Error loading config: {e}")
        print("=" * 50)
        return False

if __name__ == "__main__":
    imports_ok = test_imports()
    config_ok = test_config()
    
    if imports_ok and config_ok:
        print("\n✓ Setup verified! You can now run: python src/vinted_scraper.py")
    else:
        print("\n[!] Setup verification failed. Please check errors above.")
        sys.exit(1)
