"""Tuần 8 – Kiểm thử Cookies, đăng nhập và lịch sử trình duyệt.
Chạy từ thư mục gốc: python -m pytest -v -s tuan-08/test_tuan8.py
Tuỳ chọn Selenium Grid: đặt biến SELENIUM_REMOTE_URL.
"""
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE = "https://the-internet.herokuapp.com"
USERNAME = "tomsmith"
PASSWORD = "SuperSecretPassword!"
TIMEOUT = 15


def login(driver):
    driver.get(f"{BASE}/login")
    driver.find_element(By.ID, "username").send_keys(USERNAME)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    wait = WebDriverWait(driver, TIMEOUT)
    wait.until(EC.url_contains("/secure"))
    wait.until(EC.text_to_be_present_in_element(
        (By.ID, "flash"), "You logged into a secure area!"
    ))


def test_tc01_login_thanh_cong(driver):
    login(driver)
    assert driver.current_url.endswith("/secure")


def test_tc02_lay_danh_sach_cookie(driver):
    login(driver)
    cookies = driver.get_cookies()
    print("Danh sách tên cookie sau login:", [c["name"] for c in cookies])
    assert isinstance(cookies, list)
    # Ứng dụng demo có thể thay đổi tên hoặc cách tạo cookie.
    # Không kiểm tra cố định tên cookie phiên.


def test_tc03_get_cookie_theo_ten(driver):
    driver.get(f"{BASE}/login")
    driver.add_cookie({"name": "t8_test", "value": "cookie_demo", "path": "/"})
    cookie = driver.get_cookie("t8_test")
    assert cookie is not None
    assert cookie["value"] == "cookie_demo"


def test_tc04_them_cookie(driver):
    driver.get(f"{BASE}/login")  # Phải vào domain trước khi thêm cookie
    driver.add_cookie({"name": "t8_added", "value": "selenium_week8", "path": "/"})
    assert driver.get_cookie("t8_added")["value"] == "selenium_week8"


def test_tc05_xoa_mot_cookie(driver):
    driver.get(f"{BASE}/login")
    driver.add_cookie({"name": "t8_delete", "value": "temp", "path": "/"})
    assert driver.get_cookie("t8_delete") is not None
    driver.delete_cookie("t8_delete")
    assert driver.get_cookie("t8_delete") is None


def test_tc06_xoa_tat_ca_cookie(driver):
    driver.get(f"{BASE}/login")
    driver.add_cookie({"name": "t8_a", "value": "1", "path": "/"})
    driver.add_cookie({"name": "t8_b", "value": "2", "path": "/"})
    driver.delete_all_cookies()
    assert driver.get_cookies() == []


def test_tc07_refresh_giu_phien_dang_nhap(driver):
    login(driver)
    driver.refresh()
    wait = WebDriverWait(driver, TIMEOUT)
    wait.until(EC.url_contains("/secure"))
    wait.until(EC.visibility_of_element_located((By.LINK_TEXT, "Logout")))


def test_tc08_back_forward_va_current_url(driver):
    driver.get(f"{BASE}/login")
    assert driver.current_url.endswith("/login")
    driver.get(f"{BASE}/status_codes")
    assert driver.current_url.endswith("/status_codes")
    driver.back()
    WebDriverWait(driver, TIMEOUT).until(EC.url_contains("/login"))
    assert driver.current_url.endswith("/login")
    driver.forward()
    WebDriverWait(driver, TIMEOUT).until(EC.url_contains("/status_codes"))
    assert driver.current_url.endswith("/status_codes")


def test_tc09_by_link_text(driver):
    driver.get(f"{BASE}/status_codes")
    driver.find_element(By.LINK_TEXT, "200").click()
    WebDriverWait(driver, TIMEOUT).until(EC.url_contains("/status_codes/200"))
    assert driver.current_url.endswith("/status_codes/200")
    assert "200" in driver.find_element(By.TAG_NAME, "body").text


def test_tc10_remote_webdriver_tuong_thich(driver):
    # Chạy cùng một bộ test ở local hoặc Selenium Grid qua SELENIUM_REMOTE_URL.
    driver.get(f"{BASE}/login")
    assert driver.title == "The Internet"
    assert driver.session_id
    print("WebDriver session:", driver.session_id)
    print("Chế độ:", "Remote" if os.getenv("SELENIUM_REMOTE_URL") else "Local")


def test_tc11_xoa_cookie_phien_khong_con_truy_cap_secure(driver):
    login(driver)
    driver.delete_all_cookies()
    driver.get(f"{BASE}/secure")
    WebDriverWait(driver, TIMEOUT).until(EC.url_contains("/login"))
    message = WebDriverWait(driver, TIMEOUT).until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )
    assert "You must login" in message.text
