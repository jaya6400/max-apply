import time
import argparse, sys, io

# Fix Windows encoding issues
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from form_filler import FormFiller
from cookie_manager import save_cookies, load_cookies

class LinkedInNavigator:
    def __init__(self, headless=False):
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument('--headless=new')
            options.add_argument('--disable-gpu')
            options.add_argument('--no-sandbox')
        
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )
        self.wait = WebDriverWait(self.driver, 10)
    
    def login_manual(self):
        """Open LinkedIn and wait for manual login"""
        # Try to load existing cookies first
        if load_cookies(self.driver):
            print("✅ Using saved session")
            return
        
        # If no cookies, do manual login
        print("🔐 Opening LinkedIn login page...")
        self.driver.get("https://www.linkedin.com/login")
        
        print("\n" + "="*60)
        print("⏸️  PLEASE LOGIN TO LINKEDIN IN THE BROWSER")
        print("="*60)
        print("1. Enter your email and password")
        print("2. Complete any verification if needed")
        print("3. Wait until you see your LinkedIn feed")
        print("\nPress Enter here after you've logged in...")
        print("="*60 + "\n")
        
        input()
        
        # Save cookies for future use
        save_cookies(self.driver)
        
        print("✅ Continuing with automation...")
        time.sleep(2)
    
    def open_job(self, job_url):
        """Navigate to a LinkedIn job posting"""
        print(f"\n🔍 Opening job: {job_url}")
        self.driver.get(job_url)
        time.sleep(5)
        print("✅ Job page loaded")
    
    def find_easy_apply_button(self):
        """Find and return the Easy Apply button"""
        try:
            selectors = [
                "//button[contains(@class, 'jobs-apply-button')]",
                "//button[contains(., 'Easy Apply')]",
                "//button[contains(., 'Apply')]",
                "//span[contains(text(), 'Easy Apply')]/ancestor::button"
            ]
            
            for selector in selectors:
                try:
                    button = self.wait.until(
                        EC.presence_of_element_located((By.XPATH, selector))
                    )
                    print(f"✅ Found Easy Apply button")
                    return button
                except:
                    continue
            
            print("❌ Couldn't find Easy Apply button")
            return None
            
        except Exception as e:
            print(f"❌ Error finding button: {e}")
            return None
    
    def click_easy_apply(self):
        """Click the Easy Apply button"""
        button = self.find_easy_apply_button()
        if button:
            try:
                button.click()
                time.sleep(3)
                print("✅ Clicked Easy Apply")
                return True
            except Exception as e:
                print(f"❌ Error clicking button: {e}")
                return False
        return False
    
    def close(self):
        """Close the browser"""
        self.driver.quit()
        print("\n✅ Browser closed")


def main():
    """Main function with command line arguments"""
    parser = argparse.ArgumentParser(
        description='MaxApply - LinkedIn Job Application Automation',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python linkedin_navigator.py -n "John Doe" -e "john@email.com" -p "+91-9876543210" -l "https://linkedin.com/in/john" --exp-years 2 --exp-months 3
        """
    )
    
    # Required arguments
    parser.add_argument('-n', '--name', required=True, help='Your full name')
    parser.add_argument('-e', '--email', required=True, help='Your email address')
    parser.add_argument('-p', '--phone', required=True, help='Your phone number')
    parser.add_argument('-l', '--linkedin', required=True, help='Your LinkedIn profile URL')
    
    # Optional arguments
    parser.add_argument('--exp-years', default='0', help='Years of experience (default: 0)')
    parser.add_argument('--exp-months', default='0', help='Additional months of experience (default: 0)')
    parser.add_argument('--location', default='Jamshedpur', help='Your city/location (default: Jamshedpur)')
    parser.add_argument('--country-code', default='India (+91)', help='Phone country code (default: India (+91))')
    parser.add_argument('-j', '--job-url', help='Job URL to apply (optional)')
    parser.add_argument('--submit', action='store_true', help='Actually submit application (default: test mode)')
    parser.add_argument('--headless', action='store_true', help='Run in headless mode (no browser window)')

    # Parse arguments FIRST ✅
    args = parser.parse_args()
    
    # Build user data from arguments
    USER_DATA = {
        "name": args.name,
        "email": args.email,
        "phone": args.phone,
        "linkedin": args.linkedin,
        "experience_years": args.exp_years,
        "experience_months": args.exp_months,
        "location": args.location,
        "country_code": args.country_code
    }
    
    print("🧪 MaxApply - LinkedIn Job Application Automation\n")
    
    print("📋 Using profile:")
    print(f"   Name: {USER_DATA['name']}")
    print(f"   Email: {USER_DATA['email']}")
    print(f"   Phone: {USER_DATA['phone']}")
    print(f"   Experience: {USER_DATA['experience_years']} years, {USER_DATA['experience_months']} months")
    print(f"   Location: {USER_DATA['location']}")
    print(f"   Country Code: {USER_DATA['country_code']}")
    print()
    
    if not args.submit:
        print("⚠️  TEST MODE: Will NOT actually submit")
        print("   Add --submit flag to submit for real\n")
    else:
        print("🎯 LIVE MODE: Will submit application!\n")
    
    # Create navigator with headless option ✅
    nav = LinkedInNavigator(headless=args.headless)
    
    try:
        # Step 1: Login
        nav.login_manual()
        
        # Step 2: Get job URL
        if args.job_url:
            job_url = args.job_url
        else:
            print("\nFind a job with Easy Apply:")
            print("1. Go to linkedin.com/jobs in your browser")
            print("2. Search for your desired role")
            print("3. Click on a job with 'Easy Apply' button")
            print("4. Copy the URL from address bar\n")
            job_url = input("Paste job URL: ")
        
        # Step 3: Navigate to job
        nav.open_job(job_url)
        
        # Step 4: Click Easy Apply
        if nav.click_easy_apply():
            print("\n" + "="*60)
            print("✅ Application form opened!")
            print("="*60)
            
            # Step 5: Complete entire application
            filler = FormFiller(nav.driver)
            
            result = filler.complete_application(USER_DATA, actually_submit=args.submit)

            if result:
                print("\n" + "="*60)
                print("🎉 APPLICATION FLOW COMPLETED!")
                print("="*60)
                
                if args.submit:
                    print("\n✅ Application submitted successfully!")
                    print("   Check LinkedIn 'My Jobs' → 'Applied' to verify")
                else:
                    print("\n📊 Summary:")
                    print("   ✅ All pages filled")
                    print("   ✅ Ready to submit")
                    print("   ⚠️  Not submitted (test mode)")
                    print("\n💡 Run with --submit flag to actually apply")
            else:
                print("\n" + "="*60)
                print("❌ APPLICATION INCOMPLETE!")
                print("="*60)
                print("\n⚠️  Issues:")
                print("   • Submit button not found after all steps")
                print("   • Form may have additional questions")
                print("   • LinkedIn may have changed their form structure")
                print("\n💡 Check the browser to see what happened")
                
            print("\n💰 Estimated cost: ~$0.15 - $0.25")

            # Only wait for input if running from CLI (interactive terminal)
            # Don't block when called from API
            if not args.headless and sys.stdin and sys.stdin.isatty():
                input("\nPress Enter to close browser...")
            else:
                print("Closing browser in 2 seconds...")
                time.sleep(2)
        
        else:
            print("\n⚠️  This job doesn't have Easy Apply")
            print("   Try a different job URL")
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
    
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        nav.close()


if __name__ == "__main__":
    main()