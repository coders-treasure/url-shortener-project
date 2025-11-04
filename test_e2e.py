import pytest
import re

def test_shorten_and_redirect(page):
    """
    Tests the full user workflow with Playwright:
    1. Go to the site
    2. Shorten a URL
    3. Visit the new short URL
    4. Verify the redirect worked
    """
    long_url_to_test = "https://www.google.com/"

    # 1. Go to the running application
    # IMPORTANT: Your app must be running!
    page.goto("http://127.0.0.1:5000")

    # 2. Find elements and fill the form
    # Playwright has modern "locators"
    page.get_by_placeholder("Enter your long URL here...").fill(long_url_to_test)
    page.get_by_role("button", name="Shorten").click()

    # 4. Get the new short URL
    # We wait for the result text to appear
    result_text = page.locator(".result").inner_text()
    assert "Your short URL is:" in result_text

    # Use regex to find the URL in the text
    # This is a robust way to find "http://..."
    match = re.search(r"(http://[^\s]+)", result_text)
    assert match, "Could not find a URL in the result text"
    short_url = match.group(1)

    # 5. Visit the new short URL
    print(f"Visiting new short URL: {short_url}")

    # We use page.goto() and it automatically handles the redirect
    response = page.goto(short_url)

    # 6. Verify that we were redirected to the correct long URL
    # We check the final URL of the page
    final_url = page.url
    assert final_url == long_url_to_test
    print("Redirect successful!")