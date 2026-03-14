import boto3
import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Initialize
bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')

def ask_nova(question):
    """Ask Nova Lite for intelligent decisions"""
    response = bedrock.invoke_model(
        modelId='us.amazon.nova-2-lite-v1:0',
        body=json.dumps({
            "messages": [{"role": "user", "content": [{"text": question}]}],
            "inferenceConfig": {"max_new_tokens": 50}
        })
    )
    result = json.loads(response['body'].read())
    # Extract just the first search term
    full_response = result['output']['message']['content'][0]['text'].strip()
    # Get first line or first quoted term
    search_term = full_response.split('\n')[0].replace('"', '').replace('1. ', '')
    return search_term

print("🧪 Testing Smart Selenium + Nova Lite (Fixed)...\n")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

try:
    # Go to Google
    driver.get("https://www.google.com")
    print("✅ Step 1: Browser opened")
    
    # Wait for page to fully load
    time.sleep(2)
    
    # Ask Nova what to search for
    search_term = ask_nova("Suggest ONE short search term about AI hackathons. Reply with just the search term, nothing else.")
    print(f"✅ Step 2: Nova suggested: '{search_term}'")
    
    # Find search box with explicit wait (handles page loading)
    wait = WebDriverWait(driver, 10)
    search_box = wait.until(
        EC.presence_of_element_located((By.NAME, "q"))
    )
    
    # Type the search term
    search_box.clear()  # Clear any existing text
    search_box.send_keys(search_term)
    print(f"✅ Step 3: Typed '{search_term}' in search box")
    
    # Press Enter to search
    search_box.send_keys(Keys.RETURN)
    print("✅ Step 4: Search executed")
    
    # Wait for results
    time.sleep(2)
    
    print("\n" + "="*60)
    print("🎉 SUCCESS! SMART SELENIUM + NOVA LITE WORKS!")
    print("="*60)
    print("\n✅ What just happened:")
    print("   1. Selenium controlled the browser")
    print("   2. Nova Lite made intelligent decision")
    print("   3. Together = AI-powered automation")
    print("\n💰 Cost: ~$0.01")
    print("\n✅ THIS IS YOUR WINNING APPROACH!")
    print("✅ You're ready to build MaxApply!")
    
    time.sleep(3)  # Keep browser open to see results
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    
finally:
    driver.quit()
    print("\n✅ Browser closed")