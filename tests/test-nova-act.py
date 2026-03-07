import os
os.environ['AWS_DEFAULT_REGION'] = 'us-east-1'

from nova_act import NovaAct

print("🚀 Testing Nova Act from India...\n")
print("⏳ First run takes 1-2 minutes (downloading browser)...\n")

try:
    with NovaAct(starting_page="https://www.google.com") as nova:
        print("✅ Step 1: Browser opened successfully!")
        
        nova.act("type 'Amazon Nova Hackathon' in the search box")
        print("✅ Step 2: Typed in search box!")
        
        nova.act("press Enter or click the search button")
        print("✅ Step 3: Search executed!")
        
        print("\n🎉 AMAZING! Nova Act works from India!")
        print("💰 Estimated cost: ~$0.50")
        print("\n✅ You can build Apply as planned!")
        
except Exception as e:
    print(f"\n❌ Nova Act Error: {e}\n")
    
    error_str = str(e).lower()
    
    if "region" in error_str or "not available" in error_str:
        print("⚠️  Nova Act appears to be US-only")
        print("\n" + "="*60)
        print("BACKUP PLAN: Selenium + Nova Lite (Still Wins!)")
        print("="*60)
        print("\n✅ What changes:")
        print("   - Use Selenium for browser control (free, works globally)")
        print("   - Use Nova Lite for intelligent decisions (works, just tested!)")
        print("   - Same UI Automation category")
        print("   - Actually CHEAPER: $5-10 vs $20-25")
        print("   - Same impact story")
        print("\n✅ You already proved Nova Lite works!")
        print("✅ Selenium is easier to debug")
        print("✅ Still a strong hackathon project")
        
    else:
        print("Different error - might be fixable!")
        print("\nTroubleshooting:")
        print("1. Check internet connection")
        print("2. Try: pip install --upgrade nova-act")
        print("3. Check if Playwright installed: pip show playwright")
