from pages.geolocation_page import GeolocationPage


def test_mock_geolocation_hanoi(driver):
    target_lat, target_lon = 21.0285, 105.8542
    page = GeolocationPage(driver).load()
    page.mock_geolocation(target_lat, target_lon)

    lat, lon = page.request_location()
    assert abs(lat - target_lat) < 0.001
    assert abs(lon - target_lon) < 0.001
