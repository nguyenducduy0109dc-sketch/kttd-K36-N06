import pytest


BASE_URL = "https://the-internet.herokuapp.com/login"


@pytest.fixture(autouse=True)
def open_login(driver):
    driver.get(BASE_URL)


def test_them_va_lay_cookie_theo_ten(driver):
    driver.add_cookie({"name": "t8_test", "value": "cookie_demo", "path": "/"})

    cookie = driver.get_cookie("t8_test")

    assert cookie is not None
    assert cookie["value"] == "cookie_demo"


def test_xoa_mot_cookie(driver):
    driver.add_cookie({"name": "t8_delete", "value": "temporary", "path": "/"})
    assert driver.get_cookie("t8_delete") is not None

    driver.delete_cookie("t8_delete")

    assert driver.get_cookie("t8_delete") is None


def test_xoa_tat_ca_cookie(driver):
    driver.add_cookie({"name": "t8_a", "value": "1", "path": "/"})
    driver.add_cookie({"name": "t8_b", "value": "2", "path": "/"})

    driver.delete_all_cookies()

    assert driver.get_cookies() == []
