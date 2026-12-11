from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage


def test_login_success_and_logout(driver):
    page = LoginPage(driver).load()
    page.login("tomsmith", "SuperSecretPassword!")

    assert page.is_in_secure_area()
    assert "You logged into a secure area!" in page.get_flash_message()

    page.logout()
    assert "You logged out of the secure area!" in page.get_flash_message()


def test_login_invalid_credentials(driver):
    page = LoginPage(driver).load()
    page.login("wrong_user", "wrong_pass")

    assert not page.is_in_secure_area()
    assert "Your username is invalid!" in page.get_flash_message()


def test_session_cookies_lifecycle(driver):
    page = LoginPage(driver).load()
    page.login("tomsmith", "SuperSecretPassword!")
    assert page.is_in_secure_area()

    page.add_custom_cookie("team_w4", "week11")
    cookie = page.get_cookie_by_name("team_w4")
    assert cookie is not None and cookie["value"] == "week11"
    assert len(page.get_all_cookies()) >= 1

    page.clear_cookies_and_refresh()
    page.wait.until(EC.url_contains("/login"))
    assert "You must login to view the secure area!" in page.get_flash_message()
