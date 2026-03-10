import pickle
import os
from pathlib import Path

COOKIE_FILE = Path.home() / '.maxapply_cookies.pkl'

def save_cookies(driver):
    """Save cookies after manual login"""
    cookies = driver.get_cookies()
    with open(COOKIE_FILE, 'wb') as f:
        pickle.dump(cookies, f)
    print(f"✅ Cookies saved to {COOKIE_FILE}")

def load_cookies(driver):
    """Load saved cookies"""
    if not os.path.exists(COOKIE_FILE):
        return False
    
    try:
        driver.get("https://www.linkedin.com")
        with open(COOKIE_FILE, 'rb') as f:
            cookies = pickle.load(f)
        
        for cookie in cookies:
            driver.add_cookie(cookie)
        
        driver.refresh()
        print("Loaded saved cookies")
        return True
    except Exception as e:
        print(f"Error loading cookies: {e}")
        return False