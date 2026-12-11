from pages.notification_redirect_page import NotificationPage, RedirectorPage


def test_notification_message_updates_stably(driver):
    page = NotificationPage(driver).load()
    valid_messages = [
        "Action successful",
        "Action unsuccesful, please try again",
    ]
    for _ in range(2):
        msg = page.trigger_new_notification()
        assert any(expected in msg for expected in valid_messages)


def test_redirector_and_back_navigation(driver):
    page = RedirectorPage(driver).load()
    redirected_url = page.click_redirect_and_wait("/status_codes")
    assert "/status_codes" in redirected_url

    back_url = page.go_back_and_wait("/redirector")
    assert "/redirector" in back_url
