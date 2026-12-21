import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"


def login_and_add_item(page: Page, item_test_ids: list[str]):
    page.goto(BASE_URL)
    page.locator('[data-test="username"]').fill("standard_user")
    page.locator('[data-test="password"]').fill("secret_sauce")
    page.locator('[data-test="login-button"]').click()
    for test_id in item_test_ids:
        page.locator(f'[data-test="{test_id}"]').click()
    page.locator('[data-test="shopping-cart-link"]').click()
    page.locator('[data-test="checkout"]').click()

"""TC-CHECKOUT-003"""
@pytest.mark.ui
def test_checkout_complete_order(page: Page):
    login_and_add_item(page, ["add-to-cart-sauce-labs-backpack"])

    page.locator('[data-test="firstName"]').fill("Bao")
    page.locator('[data-test="lastName"]').fill("Kha")
    page.locator('[data-test="postalCode"]').fill("70000")
    page.locator('[data-test="continue"]').click()

    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")
    page.locator('[data-test="finish"]').click()

    expect(page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
    expect(page.locator('[data-test="complete-header"]')).to_have_text(
        "Thank you for your order!"
    )
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_have_count(0)

    page.locator('[data-test="back-to-products"]').click()
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".title")).to_have_text("Products")

    """TC-CHECKOUT-007"""
@pytest.mark.ui
def test_checkout_missing_first_name(page: Page):
    login_and_add_item(page, ["add-to-cart-sauce-labs-backpack"])

    page.locator('[data-test="lastName"]').fill("Kha")
    page.locator('[data-test="postalCode"]').fill("70000")
    page.locator('[data-test="continue"]').click()

    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
    expect(page.locator('[data-test="error"]')).to_contain_text(
        "Error: First Name is required"
    )

    """TC-CHECKOUT-017"""
@pytest.mark.ui
def test_checkout_total_multiple_items(page: Page):
    login_and_add_item(
        page,
        [
            "add-to-cart-sauce-labs-backpack",
            "add-to-cart-sauce-labs-bike-light",
        ],
    )

    page.locator('[data-test="firstName"]').fill("Bao")
    page.locator('[data-test="lastName"]').fill("Kha")
    page.locator('[data-test="postalCode"]').fill("70000")
    page.locator('[data-test="continue"]').click()

    expect(page.locator('[data-test="subtotal-label"]')).to_have_text(
        "Item total: $39.98"
    )
    expect(page.locator('[data-test="tax-label"]')).to_have_text("Tax: $3.20")
    expect(page.locator('[data-test="total-label"]')).to_have_text(
        "Total: $43.18"
    )