# import logging
# from playwright.sync_api import sync_playwright
# import time

# logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
# def browser_path():
#     pass

# def run_indigo_task():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         context = browser.new_context(viewport={'width': 1920, 'height': 1080})
#         page = context.new_page()

#         page.goto("https://www.goindigo.in/account/my-bookings.html?linkNav=Find%20%26%20gitview%20booking%7CMy%20trips%7CTrips")
#         page.wait_for_load_state("domcontentloaded")

#         # page.get_by_text("Trips", exact=True).first.click(force=True)
#         # page.get_by_text("Find and view booking").first.click(force=True)

#         # page.wait_for_load_state("networkidle") 

#         page.get_by_placeholder("PNR").fill("ABC123XYZ")
#         page.get_by_placeholder("Email").fill("test_user_fake@example.com")

#         page.get_by_role("button", name="Get Started").click(force=True)
#         time.sleep(100)

#         try:
#             error_message = page.locator("text=details entered by you are incorrect")
#             error_message.wait_for(timeout=5000)
#             logging.error("FLAG PLANTED: The invalid PNR pop-up was successfully triggered and detected.")
            
#         except Exception:
#             logging.info("Task failed: The pop-up did not appear within 5 seconds.")

#         page.wait_for_timeout(3000) 
#         browser.close()

# if __name__ == "__main__":
#     run_indigo_task()



# 2nd 
# import logging
# from playwright.sync_api import sync_playwright

# # Setup logging
# logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

# def run_indigo_task():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         context = browser.new_context(viewport={'width': 1920, 'height': 1080})
#         page = context.new_page()

#         logging.info("Navigating to Indigo Bookings...")
#         page.goto("https://www.goindigo.in/account/my-bookings.html?linkNav=Find%20%26%20gitview%20booking%7CMy%20trips%7CTrips")
#         page.wait_for_load_state("domcontentloaded")

#         logging.info("Filling form details...")
#         page.get_by_placeholder("PNR").fill("ABC123XYZ")
#         page.get_by_placeholder("Email").fill("test_user_fake@example.com")

#         # Click the button
#         page.get_by_role("button", name="Get Started").click(force=True)
        
#         # REMOVED time.sleep(). Playwright handles the waiting below.
#         logging.info("Waiting for error message...")

#         try:
#             # Better way to locate text in Playwright
#             error_message = page.get_by_text("details entered by you are incorrect")
            
#             # This waits dynamically. It pauses ONLY until the message appears (max 5 seconds).
#             error_message.wait_for(timeout=5000)
#             logging.error("FLAG PLANTED: The invalid PNR pop-up was successfully triggered and detected.")
            
#         except Exception:
#             logging.info("Task failed: The pop-up did not appear within 5 seconds.")

#         # Brief pause just so you can visually see the result before the browser closes
#         page.wait_for_timeout(7000) 
#         browser.close()

# if __name__ == "__main__":
#     run_indigo_task()

# 3rd 
import logging
import time
import random
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth # <--- 1. NEW IMPORT SYNTAX

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def random_pause(min_seconds=1.0, max_seconds=3.0):
    time.sleep(random.uniform(min_seconds, max_seconds))

def run_indigo_journey_stealth():
    # 2. NEW STEALTH WRAPPER: This wraps around sync_playwright()
    with Stealth().use_sync(sync_playwright()) as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()

        # 3. THE OLD stealth_sync(page) LINE IS COMPLETELY DELETED HERE.
        # The Stealth wrapper at the top now handles it automatically.

        logging.info("Step 1: Navigating to Homepage...")
        page.goto("https://www.goindigo.in/")
        page.wait_for_load_state("domcontentloaded")
        
        # ... the rest of your script remains exactly the same ...