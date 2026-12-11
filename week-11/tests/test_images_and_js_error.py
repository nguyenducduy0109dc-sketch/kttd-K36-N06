from pages.images_js_page import BrokenImagesPage, JavaScriptErrorPage


def test_detect_broken_images(driver):
    page = BrokenImagesPage(driver).load()
    broken, valid = page.get_broken_and_valid_images()

    assert len(broken) == 2
    assert len(valid) >= 1


def test_capture_javascript_onload_error(driver):
    page = JavaScriptErrorPage(driver).load()
    severe_logs = page.get_severe_browser_logs()

    assert len(severe_logs) > 0
    assert any("Cannot read properties of undefined" in log["message"] for log in severe_logs)
