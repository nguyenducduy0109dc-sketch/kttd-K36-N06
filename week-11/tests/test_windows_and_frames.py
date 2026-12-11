from pages.windows_frames_page import WindowsPage, NestedFramesPage


def test_multiple_windows(driver):
    page = WindowsPage(driver).load()
    original_handle = page.open_new_window_and_switch()

    assert page.get_heading() == "New Window"

    page.close_current_and_return(original_handle)
    assert "Opening a new window" in page.get_heading()


def test_nested_frames(driver):
    page = NestedFramesPage(driver).load()
    top_texts = page.get_top_frames_text()
    bottom_text = page.get_bottom_frame_text()

    assert top_texts["left"] == "LEFT"
    assert top_texts["middle"] == "MIDDLE"
    assert top_texts["right"] == "RIGHT"
    assert bottom_text == "BOTTOM"
