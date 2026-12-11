from urllib.error import HTTPError
from urllib.request import (
    HTTPBasicAuthHandler,
    HTTPDigestAuthHandler,
    HTTPPasswordMgrWithDefaultRealm,
    build_opener,
)

import pytest
from selenium.webdriver.common.by import By


@pytest.mark.parametrize("path", ["basic_auth", "digest_auth"])
def test_authentication_with_valid_credentials(driver, base_url, path):
    authenticated_url = base_url.replace("https://", "https://admin:admin@")
    driver.get(f"{authenticated_url}/{path}")

    assert driver.title == "The Internet"
    assert driver.current_url.endswith(f"/{path}")
    assert driver.find_element(By.TAG_NAME, "h3").text
    assert "Congratulations" in driver.find_element(By.TAG_NAME, "p").text
    assert "Congratulations" in driver.page_source


@pytest.mark.parametrize(
    "path, auth_handler, scheme",
    [
        ("basic_auth", HTTPBasicAuthHandler, "basic"),
        ("digest_auth", HTTPDigestAuthHandler, "digest"),
    ],
)
def test_invalid_credentials_are_rejected(base_url, path, auth_handler, scheme):
    url = f"{base_url}/{path}"
    passwords = HTTPPasswordMgrWithDefaultRealm()
    passwords.add_password(None, url, "admin", "wrong")
    opener = build_opener(auth_handler(passwords))
    # Kiểm tra HTTP 401 trực tiếp để tự động hóa ca sai mật khẩu.
    with pytest.raises(HTTPError) as rejected:
        opener.open(url, timeout=20)
    with rejected.value as response:
        assert response.code == 401
        challenge = response.headers.get("WWW-Authenticate", "")
        assert challenge.split(" ", 1)[0].lower() == scheme
