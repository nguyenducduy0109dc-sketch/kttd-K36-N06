from selenium.webdriver.common.by import By


def test_detects_two_broken_images(driver, base_url):
    driver.get(f"{base_url}/broken_images")
    example = driver.find_element(By.CSS_SELECTOR, "div.example")
    images = example.find_elements(By.TAG_NAME, "img")
    assert len(images) == 3

    broken_sources = [
        image.get_attribute("src")
        for image in images
        if driver.execute_script("return arguments[0].naturalWidth", image) == 0
    ]
    assert len(broken_sources) == 2
    assert all(broken_sources)


def test_captures_javascript_onload_error_from_browser_log(driver, base_url):
    driver.get(f"{base_url}/javascript_error")
    browser_logs = driver.get_log("browser")
    severe_logs = [entry for entry in browser_logs if entry["level"] == "SEVERE"]

    assert severe_logs, f"No JavaScript error found. Browser logs: {browser_logs}"
    assert any(
        "javascript_error" in entry["message"] and "Uncaught" in entry["message"]
        for entry in severe_logs
    ), severe_logs
