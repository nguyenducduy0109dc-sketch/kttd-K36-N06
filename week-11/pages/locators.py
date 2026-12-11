from selenium.webdriver.common.by import By


class LoginLocators:
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MSG = (By.ID, "flash")
    LOGOUT_BTN = (By.LINK_TEXT, "Logout")


class WindowsLocators:
    CLICK_HERE_LINK = (By.LINK_TEXT, "Click Here")
    HEADING = (By.TAG_NAME, "h3")


class NestedFramesLocators:
    FRAME_TOP = (By.NAME, "frame-top")
    FRAME_BOTTOM = (By.NAME, "frame-bottom")
    FRAME_LEFT = (By.NAME, "frame-left")
    FRAME_MIDDLE = (By.NAME, "frame-middle")
    FRAME_RIGHT = (By.NAME, "frame-right")
    BODY = (By.TAG_NAME, "body")
    MIDDLE_CONTENT = (By.ID, "content")


class NotificationLocators:
    CLICK_HERE_LINK = (By.LINK_TEXT, "Click here")
    FLASH_MSG = (By.ID, "flash")


class RedirectorLocators:
    REDIRECT_LINK = (By.ID, "redirect")


class StatusCodesLocators:
    CODE_200 = (By.LINK_TEXT, "200")
    CODE_404 = (By.LINK_TEXT, "404")
    CONTENT = (By.CSS_SELECTOR, ".example p")


class BrokenImagesLocators:
    ALL_IMAGES = (By.TAG_NAME, "img")
    EXAMPLE_IMAGES = (By.CSS_SELECTOR, ".example img")


class GeolocationLocators:
    WHERE_AM_I_BTN = (By.XPATH, "//button[text()='Where am I?']")
    LAT_VALUE = (By.ID, "lat-value")
    LONG_VALUE = (By.ID, "long-value")
