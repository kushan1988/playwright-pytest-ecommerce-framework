import pytest
from playwright.sync_api import sync_playwright
from utils.logger import get_logger

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chromium")
    parser.addoption("--headless", action="store", default="false")


@pytest.fixture
def page(request):
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless") == "true"

    with sync_playwright() as p:
        if browser_name == "chromium":
            browser = p.chromium.launch(headless=headless)
        elif browser_name == "firefox":
            browser = p.firefox.launch(headless=headless)
        elif browser_name == "webkit":
            browser = p.webkit.launch(headless=headless)
        else:
            raise ValueError("Invalid browser")

        page = browser.new_page()
        yield page
        browser.close()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page")
        if page:
            page.screenshot(path=f"reports/{item.name}.png")

@pytest.fixture
def logger():
    return get_logger()