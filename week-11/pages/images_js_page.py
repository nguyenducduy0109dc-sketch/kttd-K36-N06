from pages.base_page import BasePage
from pages.locators import BrokenImagesLocators


class BrokenImagesPage(BasePage):
    PATH = "/broken_images"

    def load(self):
        return self.open(self.PATH)

    def get_broken_and_valid_images(self):
        images = self.find_all(BrokenImagesLocators.ALL_IMAGES)
        broken, valid = [], []
        for img in images:
            src = img.get_attribute("src")
            natural_width = self.driver.execute_script(
                "return arguments[0].naturalWidth;", img
            )
            if natural_width == 0:
                broken.append(src)
            else:
                valid.append(src)
        return broken, valid


class JavaScriptErrorPage(BasePage):
    PATH = "/javascript_error"

    def load(self):
        return self.open(self.PATH)

    def get_severe_browser_logs(self):
        logs = self.driver.get_log("browser")
        return [entry for entry in logs if entry.get("level") == "SEVERE"]
