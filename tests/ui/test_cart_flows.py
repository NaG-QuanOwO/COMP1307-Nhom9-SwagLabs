from pathlib import Path
import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com"
SHOT_DIR = Path("artifacts/screenshots")
SHOT_DIR.mkdir(parents=True, exist_ok=True)


def _login_standard_user(page: Page) -> None:
    page.goto(f"{BASE_URL}/", wait_until="domcontentloaded")
    page.locator('[data-test="username"]').fill("standard_user")
    page.locator('[data-test="password"]').fill("secret_sauce")
    page.locator('[data-test="login-button"]').click()
    expect(page).to_have_url(f"{BASE_URL}/inventory.html")


@pytest.mark.ui
def test_tc_cart_001_add_single_item_from_inventory(page: Page):
    _login_standard_user(page)

    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    expect(page.locator('[data-test="remove-sauce-labs-backpack"]')).to_be_visible()
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_have_text("1")

    page.locator('[data-test="shopping-cart-link"]').click()
    expect(page).to_have_url(f"{BASE_URL}/cart.html")
    expect(page.locator(".cart_item")).to_have_count(1)
    expect(page.locator(".inventory_item_name")).to_have_text("Sauce Labs Backpack")
    page.screenshot(path=str(SHOT_DIR / "TC-CART-001.png"), full_page=True)


@pytest.mark.ui
def test_tc_cart_003_add_two_different_items(page: Page):
    _login_standard_user(page)

    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    page.locator('[data-test="add-to-cart-sauce-labs-bike-light"]').click()
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_have_text("2")

    page.locator('[data-test="shopping-cart-link"]').click()
    expect(page).to_have_url(f"{BASE_URL}/cart.html")

    cart_items = page.locator(".cart_item")
    expect(cart_items).to_have_count(2)
    expect(cart_items.locator('[data-test="inventory-item-name"]')).to_have_text(
        ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
    )
    page.screenshot(path=str(SHOT_DIR / "TC-CART-003.png"), full_page=True)


@pytest.mark.ui
def test_tc_cart_015_remove_one_item_from_cart(page: Page):
    _login_standard_user(page)

    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    page.locator('[data-test="add-to-cart-sauce-labs-bike-light"]').click()
    page.locator('[data-test="shopping-cart-link"]').click()

    expect(page.locator(".cart_item")).to_have_count(2)
    page.locator('[data-test="remove-sauce-labs-backpack"]').click()
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_have_text("1")

    cart_items = page.locator(".cart_item")
    expect(cart_items).to_have_count(1)
    expect(cart_items.locator('[data-test="inventory-item-name"]')).to_have_text(
        ["Sauce Labs Bike Light"]
    )
    page.screenshot(path=str(SHOT_DIR / "TC-CART-015.png"), full_page=True)
