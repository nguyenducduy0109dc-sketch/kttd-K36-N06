import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def column_values(driver, table_id, column_index):
    rows = driver.find_elements(By.XPATH, f"//table[@id='{table_id}']/tbody/tr")
    return [row.find_elements(By.TAG_NAME, "td")[column_index].text for row in rows]


@pytest.mark.parametrize("table_id", ["table1", "table2"])
def test_last_name_column_sorts_both_directions(driver, base_url, table_id):
    driver.get(f"{base_url}/tables")
    table = driver.find_element(By.CSS_SELECTOR, f"#{table_id}")
    headers = table.find_elements(By.TAG_NAME, "th")
    assert len(headers) == 6

    original = column_values(driver, table_id, 0)
    headers[0].click()
    first_sort = WebDriverWait(driver, 5).until(
        lambda browser: (
            values
            if (values := column_values(browser, table_id, 0)) != original
            else False
        )
    )

    ascending = sorted(first_sort, key=str.casefold)
    descending = sorted(first_sort, key=str.casefold, reverse=True)
    assert first_sort in (ascending, descending)

    driver.find_element(By.CSS_SELECTOR, f"#{table_id} th").click()
    second_sort = WebDriverWait(driver, 5).until(
        lambda browser: (
            values
            if (values := column_values(browser, table_id, 0)) != first_sort
            else False
        )
    )
    assert second_sort == (descending if first_sort == ascending else ascending)


def test_unknown_person_is_not_in_table(driver, base_url):
    driver.get(f"{base_url}/tables")
    matches = driver.find_elements(By.XPATH, "//table[@id='table1']//td[normalize-space()='Nobody']")
    assert matches == []
