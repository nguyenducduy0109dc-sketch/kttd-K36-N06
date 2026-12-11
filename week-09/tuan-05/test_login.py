from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL_LOGIN = "https://the-internet.herokuapp.com/login"
FLASH = (By.ID, "flash")


def assert_flash(driver, expected):
    WebDriverWait(driver, 15).until(
        EC.text_to_be_present_in_element(FLASH, expected)
    )

def test_tc01_login_thanh_cong(driver):
    """TC01: Dang nhap thanh cong voi tai khoan dung"""
    driver.get(URL_LOGIN)
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    # Kiem tra chuyen huong sang trang secure va co thong bao thanh cong
    WebDriverWait(driver, 15).until(EC.url_contains("/secure"))
    assert_flash(driver, "You logged into a secure area!")

def test_tc02_login_sai_username(driver):
    """TC02: Dang nhap that bai khi nhap sai Username"""
    driver.get(URL_LOGIN)
    driver.find_element(By.ID, "username").send_keys("sai_user")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    assert_flash(driver, "Your username is invalid!")

def test_tc03_login_sai_password(driver):
    """TC03: Dang nhap that bai khi nhap sai Password"""
    driver.get(URL_LOGIN)
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("sai_pass")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    assert_flash(driver, "Your password is invalid!")

def test_tc04_login_de_trong(driver):
    """TC04: Dang nhap that bai khi de trong ca 2 o"""
    driver.get(URL_LOGIN)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    assert_flash(driver, "Your username is invalid!")

def test_tc05_dang_xuat_thanh_cong(driver):
    """TC05: Dang xuat thanh cong sau khi da dang nhap"""
    driver.get(URL_LOGIN)
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    # Bam nut Logout tai trang /secure
    wait = WebDriverWait(driver, 15)
    wait.until(EC.url_contains("/secure"))
    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Logout"))).click()
    
    # Kiem tra quay lai trang /login va co thong bao dang xuat
    wait.until(EC.url_contains("/login"))
    assert_flash(driver, "You logged out of the secure area!")
