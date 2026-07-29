from playwright.sync_api import sync_playwright, Browser, Page
import pytest


@pytest.fixture(scope="class")
def browser_context():
    with sync_playwright() as p:
        #browser: Browser = p.chromium.launch(headless=False, args=["--start-maximized"], slow_mo=50)
        browser: Browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        yield context
        context.close()
        browser.close()


@pytest.fixture(scope="class")
def page_fixture(browser_context, request):
    page: Page = browser_context.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    request.cls.page = page
    yield page

    page.close()