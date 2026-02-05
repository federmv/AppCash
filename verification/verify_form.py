from playwright.sync_api import sync_playwright, expect
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load the file
        filepath = os.path.abspath("src/index.html")
        page.goto(f"file://{filepath}")

        # Check initial state
        print("Checking initial state...")
        expect(page.get_by_role("heading", name="AppCash")).to_be_visible()
        expect(page.get_by_placeholder("Enter your email")).to_be_visible()

        # Fill form
        print("Filling form...")
        page.get_by_placeholder("Enter your email").fill("test@example.com")

        # Click submit
        print("Submitting...")
        page.get_by_role("button", name="Notify Me").click()

        # Wait for button change (Sending...)
        btn = page.get_by_role("button", name="Sending...")
        expect(btn).to_be_visible()
        # Verify spinner is present
        expect(btn.locator(".spinner")).to_be_visible()
        expect(btn.locator(".spinner")).to_have_attribute("aria-hidden", "true")

        # Wait for success message
        print("Waiting for success message...")
        expect(page.locator("#message")).to_contain_text("Thanks! We'll let you know when we launch.")

        # Take screenshot
        print("Taking screenshot...")
        page.screenshot(path="verification/verification.png")

        browser.close()
        print("Done.")

if __name__ == "__main__":
    run()
