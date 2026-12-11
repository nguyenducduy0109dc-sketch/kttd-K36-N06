from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


WAIT_SECONDS = 10


def test_entry_ad_can_be_closed_and_reopened(driver, base_url):
    driver.get(base_url)
    driver.delete_all_cookies()
    driver.get(f"{base_url}/entry_ad")
    wait = WebDriverWait(driver, WAIT_SECONDS)

    modal = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".modal")))
    assert "modal window" in modal.text.lower()
    driver.find_element(By.XPATH, "//*[normalize-space()='Close']").click()
    assert wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, ".modal")))

    driver.find_element(By.LINK_TEXT, "click here").click()
    assert wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".modal")))


def test_gallery_link_both_appears_and_disappears_after_refresh(driver, base_url):
    driver.get(f"{base_url}/disappearing_elements")
    wait = WebDriverWait(driver, WAIT_SECONDS)
    seen_states = set()

    menu_links = (By.CSS_SELECTOR, "div.example ul li a")
    for attempt in range(20):
        wait.until(EC.visibility_of_all_elements_located(menu_links))
        links = driver.find_elements(*menu_links)
        link_texts = {link.text for link in links}
        required = {"Home", "About", "Contact Us", "Portfolio"}
        gallery_present = bool(driver.find_elements(By.LINK_TEXT, "Gallery"))
        assert len(links) == len(required) + gallery_present
        assert link_texts == (required | {"Gallery"} if gallery_present else required)
        seen_states.add(gallery_present)
        if seen_states == {False, True}:
            break
        if attempt < 19:
            driver.refresh()

    assert seen_states == {False, True}, "Gallery did not change state across 20 page loads"
