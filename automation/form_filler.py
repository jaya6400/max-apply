import time
import boto3
import json
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.keys import Keys

class FormFiller:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')
    
    def find_form_fields(self):
        """Detect all input fields in the Easy Apply form"""
        print("\n🔍 Detecting text input fields...")
        
        try:
            time.sleep(2)
            
            # Find form container
            try:
                form_container = self.driver.find_element(By.CLASS_NAME, "jobs-easy-apply-content")
                search_context = form_container
            except:
                search_context = self.driver
            
            inputs = search_context.find_elements(By.TAG_NAME, "input")
            textareas = search_context.find_elements(By.TAG_NAME, "textarea")
            
            fields = []
            
            # Keywords that indicate it's NOT a form field
            skip_keywords = [
                "search",
                "filter", 
                "describe the job you want",
                "job you want",
                "by title",
                "by skill",
                "by company",
                "location"  # Job location search
            ]
            
            for element in inputs + textareas:
                try:
                    if not element.is_displayed():
                        continue
                    
                    field_type = element.get_attribute("type")
                    field_name = element.get_attribute("name") or ""
                    field_id = element.get_attribute("id") or ""
                    placeholder = element.get_attribute("placeholder") or ""
                    aria_label = element.get_attribute("aria-label") or ""
                    
                    # Skip these field types
                    if field_type in ["hidden", "submit", "button", "file", "checkbox", "radio"]:
                        continue
                    
                    # Try to find the REAL label
                    real_label = ""
                    try:
                        parent = element.find_element(By.XPATH, "..")
                        labels = parent.find_elements(By.TAG_NAME, "label")
                        if labels:
                            real_label = labels[0].text.strip()
                        
                        if not real_label:
                            for xpath in [
                                "..//label",
                                "../..//label",
                                "../preceding-sibling::label",
                                "../../preceding-sibling::label",
                                "..//span[contains(@class, 't-14')]",
                                "..//legend"
                            ]:
                                try:
                                    label_elem = element.find_element(By.XPATH, xpath)
                                    label_text = label_elem.text.strip()
                                    if label_text and len(label_text) < 100:
                                        real_label = label_text
                                        break
                                except:
                                    continue
                    
                    except Exception as e:
                        pass
                    
                    # Determine final label
                    label = real_label or placeholder or aria_label or field_name or field_id
                    label = label.replace("Required", "").replace("*", "").replace("\n", " ").strip()
                    
                    # Check if this field should be skipped
                    field_text = f"{label} {placeholder} {field_name} {field_id} {aria_label}".lower()
                    
                    if any(keyword in field_text for keyword in skip_keywords):
                        continue  # Skip this field
                    
                    if label and len(label) < 200:
                        fields.append({
                            "element": element,
                            "label": label,
                            "type": field_type,
                            "name": field_name
                        })
                        print(f"  ✅ '{label}'")
                
                except Exception as e:
                    continue
            
            if fields:
                print(f"\n✅ Found {len(fields)} text fields")
            else:
                print("  (No text fields on this page)")
            
            return fields
            
        except Exception as e:
            print(f"❌ Error detecting fields: {e}")
            return []
    
    def find_dropdowns(self):
        """Detect all dropdown/select fields in the form"""
        print("\n🔍 Detecting dropdown fields...")
        
        try:
            time.sleep(1)
            
            # Find form container
            try:
                form_container = self.driver.find_element(By.CLASS_NAME, "jobs-easy-apply-content")
                search_context = form_container
            except:
                search_context = self.driver
            
            selects = search_context.find_elements(By.TAG_NAME, "select")
            
            dropdowns = []
            
            for element in selects:
                try:
                    if not element.is_displayed():
                        continue
                    
                    field_id = element.get_attribute("id") or ""
                    field_name = element.get_attribute("name") or ""
                    aria_label = element.get_attribute("aria-label") or ""
                    
                    # Try to find associated label
                    label_text = ""
                    try:
                        parent = element.find_element(By.XPATH, "..")
                        label = parent.find_element(By.TAG_NAME, "label")
                        label_text = label.text
                    except:
                        pass
                    
                    # Determine field label
                    label = label_text or aria_label or field_name or field_id
                    label = label.replace("Required", "").replace("*", "").replace("\n", " ").strip()
                    
                    # Get all options
                    select_obj = Select(element)
                    options = [opt.text for opt in select_obj.options if opt.text.strip()]
                    
                    if label and options:
                        dropdowns.append({
                            "element": element,
                            "label": label,
                            "options": options,
                            "select": select_obj
                        })
                        print(f"  ✅ '{label[:60]}...' ({len(options)} options)")
                
                except Exception as e:
                    continue
            
            if dropdowns:
                print(f"\n✅ Found {len(dropdowns)} dropdowns")
            return dropdowns
            
        except Exception as e:
            print(f"❌ Error detecting dropdowns: {e}")
            return []
    
    def smart_field_match(self, field_label, user_data):
        """Match field using rules first, Nova as fallback"""
        label_lower = field_label.lower()
        
        # Rule-based matching (fast, accurate, no AI cost)
        
        # First name
        if "first name" in label_lower or "given name" in label_lower or "forename" in label_lower:
            name_parts = user_data['name'].split()
            return name_parts[0] if name_parts else user_data['name']
        
        # Last name
        if "last name" in label_lower or "surname" in label_lower or "family name" in label_lower:
            name_parts = user_data['name'].split()
            return name_parts[-1] if len(name_parts) > 1 else ""
        
        # Full name
        if ("full name" in label_lower or "your name" in label_lower or 
            label_lower.strip() == "name"):
            return user_data['name']
        
        # Email
        if "email" in label_lower:
            return user_data['email']
        
        # Phone (without country code for number-only fields)
        if "phone" in label_lower or "mobile" in label_lower or "contact number" in label_lower:
            # If label mentions "country code" separately, don't include it
            if "country" not in label_lower and "code" not in label_lower:
                phone = user_data['phone']
                # Strip +91 or +91- prefix if present
                phone = phone.replace("+91", "").replace("+91-", "").replace("-", "").strip()
                return phone
            return user_data['phone']
        
        # LinkedIn
        if "linkedin" in label_lower or "profile url" in label_lower or "profile link" in label_lower:
            return user_data['linkedin']
        
        # Location/City
        if "city" in label_lower or "location" in label_lower or "current location" in label_lower or "where are you based" in label_lower:
            return user_data.get('location', 'Jamshedpur')
        
        # If no rule matches, ask Nova for complex fields
        return self.ask_nova_what_to_fill(field_label, user_data)
    
    def ask_nova_what_to_fill(self, field_label, user_data):
        """Ask Nova Lite what data should go in this field"""
        prompt = f"""Fill a job application form field.

User data:
- Name: {user_data['name']}
- Email: {user_data['email']}
- Phone: {user_data['phone']}
- LinkedIn: {user_data['linkedin']}
- Experience: {user_data['experience_years']} years, {user_data['experience_months']} months

Field: "{field_label}"

Rules:
- For "why interested" or "motivation": write 1-2 sentences about genuine interest
- For "notice period": reply "Immediate" or "30 days"
- For "current CTC" or "salary": reply with a reasonable number
- For "expected CTC": reply with a slightly higher number
- For other questions: provide brief, professional answer
- If you can't determine: reply "SKIP"

Reply with ONLY the value to fill:"""
        
        try:
            response = self.bedrock.invoke_model(
                modelId='us.amazon.nova-2-lite-v1:0',
                body=json.dumps({
                    "messages": [{"role": "user", "content": [{"text": prompt}]}],
                    "inferenceConfig": {"max_new_tokens": 100, "temperature": 0.7}
                })
            )
            
            result = json.loads(response['body'].read())
            value = result['output']['message']['content'][0]['text'].strip()
            value = value.strip('"\'')
            
            return value
            
        except Exception as e:
            print(f"❌ Nova error: {e}")
            return "SKIP"
    
    def ask_nova_for_dropdown_choice(self, field_label, options, user_data):
        """Ask Nova to choose from dropdown options"""
        if len(options) > 20:
            options_str = f"First 15 options: {', '.join(options[:15])}"
        else:
            options_str = f"Options: {', '.join(options)}"
        
        prompt = f"""Select from dropdown options.

User data:
- Experience: {user_data['experience_years']} years, {user_data['experience_months']} months

Field: "{field_label}"
{options_str}

Rules:
- For "years of experience": choose "{user_data['experience_years']} years" or closest match
- For "months of experience": choose "{user_data['experience_months']} months" or closest match
- For "education": choose appropriate degree
- For "notice period": choose "Immediate" or "30 days"
- For "authorization to work": choose "Yes"
- Reply with EXACT option text from list
- If no match: reply "SKIP"

Reply with exact option:"""
        
        try:
            response = self.bedrock.invoke_model(
                modelId='us.amazon.nova-2-lite-v1:0',
                body=json.dumps({
                    "messages": [{"role": "user", "content": [{"text": prompt}]}],
                    "inferenceConfig": {"max_new_tokens": 50, "temperature": 0.3}
                })
            )
            
            result = json.loads(response['body'].read())
            choice = result['output']['message']['content'][0]['text'].strip()
            choice = choice.strip('"\'')
            
            # Verify choice is in options (exact match)
            for option in options:
                if choice.lower() == option.lower():
                    return option
            
            # Fuzzy match
            choice_lower = choice.lower()
            for option in options:
                option_lower = option.lower()
                if choice_lower in option_lower or option_lower in choice_lower:
                    return option
            
            # For experience fields, try number matching
            if "year" in field_label.lower() or "experience" in field_label.lower():
                try:
                    target_num = int(user_data['experience_years'])
                    for option in options:
                        if str(target_num) in option.split()[0]:  # Match "2 years", "2years", etc.
                            return option
                except:
                    pass
            
            if "month" in field_label.lower():
                try:
                    target_num = int(user_data['experience_months'])
                    for option in options:
                        if str(target_num) in option.split()[0]:
                            return option
                except:
                    pass
            
            return "SKIP"
            
        except Exception as e:
            print(f" Nova error: {e}")
            return "SKIP"
    
    def fill_field(self, field, value):
        """Fill a form field with the given value"""
        try:
            element = field["element"]
            element.clear()
            time.sleep(0.3)
            element.send_keys(value)
            time.sleep(0.5)
            
            print(f" Filled with: {value}")
            return True
            
        except Exception as e:
            print(f"   Error: {e}")
            return False
    
    def fill_dropdown(self, dropdown, choice):
        """Select an option from a dropdown"""
        try:
            select = dropdown["select"]
            select.select_by_visible_text(choice)
            time.sleep(0.5)
            
            print(f"   Selected: {choice}")
            return True
            
        except Exception as e:
            print(f"   Error selecting: {e}")
            return False
    
    def smart_fill_dropdowns(self, user_data):
        """Fill all dropdown fields"""
        dropdowns = self.find_dropdowns()
        
        if not dropdowns:
            return True
        
        filled_count = 0
        
        for dropdown in dropdowns:
            print(f"\n Dropdown: '{dropdown['label'][:60]}...'")
            
            label_lower = dropdown['label'].lower()
            
            # Rule 1: Phone country code
            if "country code" in label_lower or "phone country" in label_lower:
                india_option = None
                for option in dropdown['options']:
                    if "india" in option.lower() and "+91" in option:
                        india_option = option
                        break
                
                if india_option:
                    print(f"   Auto-selecting India (+91)")
                    if self.fill_dropdown(dropdown, india_option):
                        filled_count += 1
                    continue
                else:
                    print(f"    India (+91) not found in options")
            
            # Rule 2: Email dropdown (skip placeholders!)
            if "email" in label_lower and len(dropdown['options']) <= 10:
                user_email = user_data.get('email', '').lower()
                
                # Filter out placeholder options
                placeholder_texts = ['select an option', 'select', 'choose', 'please select', '']
                valid_options = [
                    opt for opt in dropdown['options'] 
                    if opt.strip().lower() not in placeholder_texts
                ]
                
                if not valid_options:
                    print(f"  ⏭  No valid email options (all placeholders)")
                    continue
                
                # Try to match user's email
                matched = False
                for option in valid_options:
                    if user_email in option.lower():
                        print(f"   Matched email: {option}")
                        if self.fill_dropdown(dropdown, option):
                            filled_count += 1
                        matched = True
                        break
                
                if not matched:
                    # Pick first valid option
                    print(f"   Using first valid option: {valid_options[0]}")
                    if self.fill_dropdown(dropdown, valid_options[0]):
                        filled_count += 1
                
                continue
            
            # Rule 3: Use Nova for complex dropdowns
            choice = self.ask_nova_for_dropdown_choice(
                dropdown['label'], 
                dropdown['options'], 
                user_data
            )
            
            if choice == "SKIP":
                print(f"  ⏭  Skipping")
                continue
            
            if self.fill_dropdown(dropdown, choice):
                filled_count += 1
        
        if filled_count > 0:
            print(f"\n Filled {filled_count}/{len(dropdowns)} dropdowns")
        return True
    
    def smart_fill_form(self, user_data):
        """Fill the current form page (text inputs AND dropdowns)"""
        print("\n Filling current page...")
        
        # Fill text fields
        fields = self.find_form_fields()
        
        if fields:
            filled_count = 0
            for field in fields:
                print(f"\n Field: '{field['label'][:60]}...'")
                
                # Use smart matching (rules + Nova fallback)
                value = self.smart_field_match(field['label'], user_data)
                
                if value == "SKIP":
                    print(f"  ⏭  Skipping")
                    continue
                
                if self.fill_field(field, value):
                    filled_count += 1
            
            if filled_count > 0:
                print(f"\n Filled {filled_count}/{len(fields)} text fields")
        
        # Fill dropdowns
        self.smart_fill_dropdowns(user_data)
        
        return True
    
    def find_next_button(self):
        """Find Next or Continue button"""
        try:
            # Look within the Easy Apply modal only
            try:
                modal = self.driver.find_element(By.CLASS_NAME, "jobs-easy-apply-content")
                buttons = modal.find_elements(By.TAG_NAME, "button")
            except:
                buttons = self.driver.find_elements(By.TAG_NAME, "button")
            
            for button in buttons:
                try:
                    if not button.is_displayed():
                        continue
                    
                    button_text = button.text.strip().lower()
                    aria_label = (button.get_attribute("aria-label") or "").lower()
                    
                    # Skip empty buttons or navigation buttons
                    if not button_text and not aria_label:
                        continue
                    if any(word in aria_label for word in ["show", "carousel", "pagination", "next collections"]):
                        continue
                    
                    # Look for Next, Continue, or Review
                    if any(word in button_text or word in aria_label for word in ["next", "continue", "review"]):
                        # Make sure it's not "Submit"
                        if "submit" not in button_text and "submit" not in aria_label:
                            return button, "next"
                
                except Exception as e:
                    continue
            
            return None, None
            
        except Exception as e:
            print(f" Error finding next button: {e}")
            return None, None
    
    def find_submit_button(self):
        """Find Submit button"""
        try:
            # Scroll down to make sure Submit button is visible
            try:
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(0.5)
            except:
                pass
            
            try:
                modal = self.driver.find_element(By.CLASS_NAME, "jobs-easy-apply-content")
                buttons = modal.find_elements(By.TAG_NAME, "button")
            except:
                buttons = self.driver.find_elements(By.TAG_NAME, "button")
            
            print(f"🔍 Checking {len(buttons)} buttons for Submit...")
            
            for button in buttons:
                try:
                    if not button.is_displayed():
                        continue
                    
                    button_text = button.text.lower()
                    aria_label = (button.get_attribute("aria-label") or "").lower()
                    
                    # Debug output
                    if button_text or aria_label:
                        print(f"  Button: '{button_text}' | Aria: '{aria_label}'")
                    
                    # Check for submit
                    if "submit" in button_text or "submit application" in aria_label:
                        print(f"  ✅ FOUND SUBMIT BUTTON!")
                        return button
                except:
                    continue
            
            print("  ❌ No Submit button found")
            return None
            
        except Exception as e:
            print(f"❌ Error finding submit button: {e}")
            return None
    
    def complete_application(self, user_data, actually_submit=False):
        """Complete entire multi-step application"""
        print("\n🚀 Starting complete application flow...")
        
        max_steps = 15  # Increased for safety
        current_step = 1
        
        while current_step <= max_steps:
            print(f"\n{'='*60}")
            print(f"📄 STEP {current_step}")
            print(f"{'='*60}")
            
            # Fill current page
            self.smart_fill_form(user_data)
            
            time.sleep(2)
            
            # ✅ CHECK FOR SUBMIT BUTTON FIRST (Priority #1)
            submit_button = self.find_submit_button()
            
            if submit_button:
                print(f"\n✅ Found Submit button: '{submit_button.text}'")
                
                if actually_submit:
                    print("\n🎯 SUBMITTING APPLICATION...")
                    try:
                        self.driver.execute_script("arguments[0].click();", submit_button)
                        time.sleep(3)
                        print("\n🎉 APPLICATION SUBMITTED!")
                        return True
                    except Exception as e:
                        print(f"❌ Error clicking submit: {e}")
                        return False
                else:
                    print("\n⚠️  NOT submitting (test mode)")
                    print("   Use --submit flag to submit for real")
                    return True
            
            # If no submit button, look for Next button
            next_button, button_type = self.find_next_button()
            
            if next_button:
                button_text = next_button.text or next_button.get_attribute("aria-label") or "Next"
                print(f"\n➡️  Clicking '{button_text}' button...")
                
                try:
                    self.driver.execute_script("arguments[0].click();", next_button)
                    time.sleep(3)
                    current_step += 1
                    continue
                except Exception as e:
                    print(f"❌ Error clicking next: {e}")
                    return False
            
            # No submit, no next - stuck or done
            print("\n⚠️  No Submit or Next button found")
            print("   Application may be incomplete or stuck")
            return False
        
        # Hit max steps without finding submit
        print(f"\n❌ Stopped after {max_steps} steps (safety limit)")
        print("⚠️  Submit button never found - application incomplete!")
        return False