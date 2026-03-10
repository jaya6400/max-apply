"""
Run this ONCE to login to LinkedIn and save your session.
Then the API can use the saved session.
"""

from linkedin_navigator import LinkedInNavigator

print("="*60)
print("MaxApply - One-Time LinkedIn Login Setup")
print("="*60)
print("\nThis will open a browser for you to login.")
print("Your session will be saved for future API use.\n")

nav = LinkedInNavigator(headless=False)

try:
    nav.login_manual()
    print("\n Session saved successfully!")
    print("You can now use the frontend without manual login.")
    print("\nThe API will use this saved session.")
    
except Exception as e:
    print(f"\ Error: {e}")

finally:
    nav.close()