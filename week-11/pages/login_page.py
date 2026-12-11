from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.locators import LoginLocators


class LoginPage(BasePage):
    PATH = "/login"

    def load(self):
        return self.open(self.PATH)

    def login(self, username, password):
        self.type_text(LoginLocators.USERNAME, username)
        self.type_text(LoginLocators.PASSWORD, password)
        self.click(LoginLocators.SUBMIT_BTN)
        return self

    def get_flash_message(self):
        return self.get_text(LoginLocators.FLASH_MSG)

    def logout(self):
        self.click(LoginLocators.LOGOUT_BTN)
        self.wait.until(EC.url_contains("/login"))

    def is_in_secure_area(self):
        return "/secure" in self.current_url

    # --- Các thao tác Cookie (T8) ---
    def get_all_cookies(self):
        return self.driver.get_cookies()

    def get_cookie_by_name(self, name):
        return self.driver.get_cookie(name)

    def add_custom_cookie(self, name, value):
        self.driver.add_cookie({"name": name, "value": value})

    def clear_cookies_and_refresh(self):
        self.driver.delete_all_cookies()
        self.refresh()
