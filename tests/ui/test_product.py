"""F02 – Product Listing & Sorting, Issue #5."""
from decimal import Decimal

import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"
CATALOG = {
    "Sauce Labs Backpack": Decimal("29.99"),
    "Sauce Labs Bike Light": Decimal("9.99"),
    "Sauce Labs Bolt T-Shirt": Decimal("15.99"),
    "Sauce Labs Fleece Jacket": Decimal("49.99"),
    "Sauce Labs Onesie": Decimal("7.99"),
    "Test.allTheThings() T-Shirt (Red)": Decimal("15.99"),
}


def _open_products(page: Page):
    page.goto(BASE_URL)
    page.locator('[data-test="username"]').fill("standard_user")
    page.locator('[data-test="password"]').fill("secret_sauce")
    page.locator('[data-test="login-button"]').click()
    expect(page).to_have_url(BASE_URL + "inventory.html")
    expect(page.locator(".title")).to_have_text("Products")
    expect(page.locator(".inventory_item")).to_have_count(len(CATALOG))
    return page.locator(".product_sort_container")


def _check_catalog(page: Page):
    items = page.locator(".inventory_item")
    expect(items).to_have_count(len(CATALOG))
    pairs = []
    for item in items.all():
        name = item.locator(".inventory_item_name").inner_text().strip()
        price = item.locator(".inventory_item_price").inner_text().strip()
        assert name in CATALOG, name
        assert price == f"${CATALOG[name]:.2f}", (name, price)
        pairs.append((name, Decimal(price[1:])))
    assert dict(pairs) == CATALOG
    return pairs


@pytest.mark.ui
def test_product_sort_by_name(page: Page):
    """TC-PRODUCT-009/010 – kiểm tra hai chiều theo tên."""
    menu = _open_products(page)
    for value in ("za", "az"):
        menu.select_option(value)
        expect(menu).to_have_value(value)
        expected = sorted(CATALOG, key=str.casefold, reverse=value == "za")
        expect(page.locator(".inventory_item_name")).to_have_text(expected)
        _check_catalog(page)


@pytest.mark.ui
def test_product_sort_by_price(page: Page):
    """TC-PRODUCT-011/012 – kiểm tra hai chiều theo giá, kể cả giá trùng."""
    menu = _open_products(page)
    for value in ("lohi", "hilo"):
        menu.select_option(value)
        expect(menu).to_have_value(value)
        expected = sorted(CATALOG.values(), reverse=value == "hilo")
        expect(page.locator(".inventory_item_price")).to_have_text(
            [f"${price:.2f}" for price in expected]
        )
        _check_catalog(page)
