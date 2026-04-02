from playwright.sync_api import sync_playwright

def verify_setup():
    print("Starting Playwright test...")
    
    with sync_playwright() as p:
        # Launch Chromium (headless=True means it runs invisibly in the background)
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # Go to a safe, fast test site
        page.goto("https://example.com")
        
        # Grab the title of the page
        title = page.title()
        
        print(f"Success! The website title is: '{title}'")
        print("Playwright is fully installed and working on this Mac.")
        
        browser.close()

if __name__ == "__main__":
    verify_setup()