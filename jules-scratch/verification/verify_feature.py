from playwright.sync_api import sync_playwright, expect
import time
import os

def run_verification():
    with sync_playwright() as p:
        # The electron object is available on the playwright instance.
        app = p.electron.launch(args=['.'])

        # Get the first window
        page = app.first_window()

        # Wait for the app to load
        expect(page.locator("#pasteUrl")).to_be_visible(timeout=30000)

        # Paste a youtube url and get info
        # Using a simple, well-known video to avoid issues with metadata fetching
        page.evaluate("(url) => window.electron.getInfo(url)", "https://www.youtube.com/watch?v=dQw4w9WgXcQ")

        # Wait for the info to load by checking for the title container to be populated
        expect(page.locator("#titleName")).to_have_value(lambda v: "Rick Astley" in v, timeout=30000)

        # Click the 'More options' button to reveal the advanced settings
        page.click("#advancedVideoToggle")

        # Wait for the advanced panel to be visible
        expect(page.locator("#advanced")).to_be_visible()

        # Take a screenshot of the component
        time_range_selector = page.locator(".time-range-container")
        expect(time_range_selector).to_be_visible()
        time_range_selector.screenshot(path="jules-scratch/verification/verification.png")

        # Close the app
        app.close()

if __name__ == "__main__":
    run_verification()