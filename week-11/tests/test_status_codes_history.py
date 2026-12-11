from selenium.webdriver.support import expected_conditions as EC
from pages.status_codes_page import StatusCodesPage


def test_status_codes_browser_history(driver):
    page = StatusCodesPage(driver).load()

    page.open_code_200()
    assert "200 status code" in page.get_description()

    page.back()
    page.wait.until(EC.url_to_be(f"{page.BASE_URL}/status_codes"))

    page.forward()
    page.wait.until(EC.url_contains("/status_codes/200"))
    assert "/status_codes/200" in page.current_url
