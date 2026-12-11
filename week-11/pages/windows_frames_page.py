from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.locators import WindowsLocators, NestedFramesLocators


class WindowsPage(BasePage):
    PATH = "/windows"

    def load(self):
        return self.open(self.PATH)

    def open_new_window_and_switch(self):
        original = self.driver.current_window_handle
        existing_count = len(self.driver.window_handles)
        self.click(WindowsLocators.CLICK_HERE_LINK)
        self.wait.until(EC.number_of_windows_to_be(existing_count + 1))

        for handle in self.driver.window_handles:
            if handle != original:
                self.driver.switch_to.window(handle)
                break
        return original

    def get_heading(self):
        return self.get_text(WindowsLocators.HEADING)

    def close_current_and_return(self, original_handle):
        self.driver.close()
        self.driver.switch_to.window(original_handle)


class NestedFramesPage(BasePage):
    PATH = "/nested_frames"

    def load(self):
        return self.open(self.PATH)

    def get_top_frames_text(self):
        self.driver.switch_to.default_content()
        self.wait.until(
            EC.frame_to_be_available_and_switch_to_it(NestedFramesLocators.FRAME_TOP)
        )

        # Đọc frame-left
        self.wait.until(
            EC.frame_to_be_available_and_switch_to_it(NestedFramesLocators.FRAME_LEFT)
        )
        left_text = self.find(NestedFramesLocators.BODY).text.strip()

        # Quay lại frame cha (frame-top) rồi vào frame-middle
        self.driver.switch_to.parent_frame()
        self.wait.until(
            EC.frame_to_be_available_and_switch_to_it(NestedFramesLocators.FRAME_MIDDLE)
        )
        middle_text = self.find(NestedFramesLocators.MIDDLE_CONTENT).text.strip()

        # Quay lại frame cha (frame-top) rồi vào frame-right
        self.driver.switch_to.parent_frame()
        self.wait.until(
            EC.frame_to_be_available_and_switch_to_it(NestedFramesLocators.FRAME_RIGHT)
        )
        right_text = self.find(NestedFramesLocators.BODY).text.strip()

        self.driver.switch_to.default_content()
        return {"left": left_text, "middle": middle_text, "right": right_text}

    def get_bottom_frame_text(self):
        self.driver.switch_to.default_content()
        self.wait.until(
            EC.frame_to_be_available_and_switch_to_it(NestedFramesLocators.FRAME_BOTTOM)
        )
        text = self.find(NestedFramesLocators.BODY).text.strip()
        self.driver.switch_to.default_content()
        return text
