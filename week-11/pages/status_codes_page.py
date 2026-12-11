from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.locators import StatusCodesLocators


class StatusCodesPage(BasePage):
    PATH = "/status_codes"

    def load(self):
        return self.open(self.PATH)

    def open_code_200(self):
        self.click(StatusCodesLocators.CODE_200)
        self.wait.until(EC.url_contains("/status_codes/200"))

    def open_code_404(self):
        self.click(StatusCodesLocators.CODE_404)
        self.wait.until(EC.url_contains("/status_codes/404"))

    def get_description(self):
        return self.get_text(StatusCodesLocators.CONTENT)
