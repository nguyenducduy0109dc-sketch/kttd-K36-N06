from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.locators import NotificationLocators, RedirectorLocators


class NotificationPage(BasePage):
    PATH = "/notification_message_rendered"

    def load(self):
        return self.open(self.PATH)

    def trigger_new_notification(self):
        old_elements = self.driver.find_elements(*NotificationLocators.FLASH_MSG)
        self.click(NotificationLocators.CLICK_HERE_LINK)
        if old_elements:
            self.wait.until(EC.staleness_of(old_elements[0]))
        return self.get_text(NotificationLocators.FLASH_MSG)


class RedirectorPage(BasePage):
    PATH = "/redirector"

    def load(self):
        return self.open(self.PATH)

    def click_redirect_and_wait(self, expected_url_part="/status_codes"):
        self.click(RedirectorLocators.REDIRECT_LINK)
        self.wait.until(EC.url_contains(expected_url_part))
        return self.current_url

    def go_back_and_wait(self, expected_url_part="/redirector"):
        self.back()
        self.wait.until(EC.url_contains(expected_url_part))
        return self.current_url
