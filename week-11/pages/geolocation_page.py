from pages.base_page import BasePage
from pages.locators import GeolocationLocators


class GeolocationPage(BasePage):
    PATH = "/geolocation"

    def load(self):
        return self.open(self.PATH)

    def mock_geolocation(self, latitude, longitude, accuracy=100):
        self.driver.execute_cdp_cmd(
            "Browser.grantPermissions",
            {
                "origin": self.BASE_URL,
                "permissions": ["geolocation"],
            },
        )
        self.driver.execute_cdp_cmd(
            "Emulation.setGeolocationOverride",
            {
                "latitude": latitude,
                "longitude": longitude,
                "accuracy": accuracy,
            },
        )

    def request_location(self):
        self.click(GeolocationLocators.WHERE_AM_I_BTN)
        lat = self.get_text(GeolocationLocators.LAT_VALUE)
        lon = self.get_text(GeolocationLocators.LONG_VALUE)
        return float(lat), float(lon)
