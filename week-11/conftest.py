import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_URL = "https://the-internet.herokuapp.com"


@pytest.fixture(scope="function")
def driver():
    options = Options()
    # Bật thu thập browser console log phục vụ T9 (/javascript_error)
    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    # Bỏ comment dòng dưới nếu muốn chạy không mở cửa sổ trình duyệt
    # options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,800")

    web_driver = webdriver.Chrome(options=options)
    yield web_driver
    web_driver.quit()
