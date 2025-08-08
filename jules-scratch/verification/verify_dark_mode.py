from playwright.sync_api import sync_playwright, expect

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    page.goto("http://localhost:3000")

    # Wait for the page to load
    page.wait_for_selector('.navigation__list__button')

    # Take a screenshot of the light mode
    page.screenshot(path="jules-scratch/verification/light_mode.png")

    # Click the theme toggle button
    button = page.locator('.navigation__list__button')
    button.click()

    # Wait for the dark mode class to be applied
    expect(page.locator('html')).to_have_class('dark-mode')

    # Take a screenshot of the dark mode
    page.screenshot(path="jules-scratch/verification/dark_mode.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
