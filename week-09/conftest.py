import os
from pathlib import Path

import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run Chrome without opening a visible window.",
    )


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture
def base_url():
    return "https://the-internet.herokuapp.com"


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,1000")
    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    if request.config.getoption("--headless") or os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")

    remote_url = os.getenv("SELENIUM_REMOTE_URL")
    browser = (
        webdriver.Remote(command_executor=remote_url, options=options)
        if remote_url
        else webdriver.Chrome(options=options)
    )
    try:
        browser.set_page_load_timeout(30)
        yield browser
        report = getattr(request.node, "rep_call", None)
        if report and report.failed:
            artifact_dir = Path("artifacts")
            artifact_dir.mkdir(exist_ok=True)
            browser.save_screenshot(str(artifact_dir / f"{request.node.name}.png"))
    finally:
        browser.quit()
