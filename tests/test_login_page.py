import pytest
from tests.pages.login_page import LoginPage
from playwright.sync_api import expect

@pytest.mark.parametrize("username,password,should_pass", [
    ("standard_user", "secret_sauce", True),
    ("invalid_user", "wrong_pass", False),
])
def test_login(page, username, password, should_pass):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login(username, password)

    if should_pass:
        expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    else:
        expect(login_page.error_message).to_be_visible()
        assert "Epic sadface" in login_page.get_error_message()