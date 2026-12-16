import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"


@pytest.mark.ui
def test_login_valid_credentials(page: Page):
    """TC-LOGIN-001: Dang nhap voi tai khoan hop le."""
    page.goto(BASE_URL)

    page.locator('[data-test="username"]').fill("standard_user")
    page.locator('[data-test="password"]').fill("secret_sauce")
    page.locator('[data-test="login-button"]').click()

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
    expect(page.locator(".title")).to_have_text("Products")


@pytest.mark.ui
def test_login_invalid_password(page: Page):
    """TC-LOGIN-002: Tu choi mat khau khong hop le."""
    page.goto(BASE_URL)

    page.locator('[data-test="username"]').fill("standard_user")
    page.locator('[data-test="password"]').fill("wrong_password")
    page.locator('[data-test="login-button"]').click()

    expect(page.locator('[data-test="error"]')).to_contain_text(
        "Username and password do not match"
    )
