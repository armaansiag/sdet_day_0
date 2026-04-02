from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        # Launch the browser (headless=False if you want to see the browser pop up)
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # Go to a website
        print("Navigating to example.com...")
        page.goto("https://example.com")
        
        # Scrape the title
        title = page.title()
        print(f"Success! The page title is: {title}")
        
        # Take a screenshot for proof
        page.screenshot(path="screenshot.png")
        print("Screenshot saved to your folder.")
        
        browser.close()

if __name__ == "__main__":
    run()