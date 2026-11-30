import os
from playwright.sync_api import sync_playwright

APP_URL = os.environ.get("https://syllabus-bot-chem1111.streamlit.app")

def run():
    if not APP_URL:
        raise ValueError("'https://syllabus-bot-chem1111.streamlit.app' environment variable is not set.")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        print(f"Visiting {APP_URL}...")
        page.goto(APP_URL, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(5000)

        wake_button = page.locator("button:has-text('Yes, get this app back up!')")
        if wake_button.is_visible():
            print("App is sleeping. Clicking wake-up button...")
            wake_button.click()
            page.wait_for_timeout(15000)

        text_input = page.locator("input[type='text'], textarea").first
        if text_input.is_visible():
            print("Found input field. Typing keep-alive text...")
            text_input.click()
            text_input.fill("AUTOMATED MESSAGE")
            text_input.press("Enter")
            page.wait_for_timeout(3000)
        else:
            print("No visible text input found, page load alone completed.")

        browser.close()
        print("Done.")

if __name__ == "__main__":
    run()

