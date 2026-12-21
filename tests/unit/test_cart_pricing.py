from decimal import Decimal
import pytest

from src.cart_pricing import CartItem, calculate_cart_total


def test_empty_cart_returns_zero():
    assert calculate_cart_total([]) == Decimal("0.00")


def test_single_item_below_free_shipping_threshold():
    items = [CartItem("SKU-1", Decimal("100000"), 1)]
    assert calculate_cart_total(items) == Decimal("130000.00")


def test_single_item_exact_free_shipping_threshold():
    items = [CartItem("SKU-1", Decimal("250000"), 2)]
    assert calculate_cart_total(items) == Decimal("500000.00")


def test_multiple_items_above_threshold():
    items = [
        CartItem("SKU-1", Decimal("300000"), 1),
        CartItem("SKU-2", Decimal("250000"), 1),
    ]
    assert calculate_cart_total(items) == Decimal("550000.00")


def test_valid_discount_keeps_free_shipping():
    items = [CartItem("SKU-1", Decimal("600000"), 1)]
    assert calculate_cart_total(items, discount_rate=Decimal("0.1")) == Decimal("540000.00")



def test_discount_drops_subtotal_below_threshold_adds_shipping():
    items = [CartItem("SKU-1", Decimal("520000"), 1)]
    assert calculate_cart_total(items, discount_rate=Decimal("0.1")) == Decimal("498000.00")


def test_max_discount_rate_boundary():
    items = [CartItem("SKU-1", Decimal("200000"), 1)]
    assert calculate_cart_total(items, discount_rate=Decimal("0.5")) == Decimal("130000.00")


def test_negative_unit_price_raises():
    items = [CartItem("SKU-1", Decimal("-1"), 1)]
    with pytest.raises(ValueError, match="Invalid item data"):
        calculate_cart_total(items)


def test_zero_quantity_raises():
    items = [CartItem("SKU-1", Decimal("100000"), 0)]
    with pytest.raises(ValueError, match="Invalid item data"):
        calculate_cart_total(items)


def test_negative_quantity_raises():
    items = [CartItem("SKU-1", Decimal("100000"), -2)]
    with pytest.raises(ValueError, match="Invalid item data"):
        calculate_cart_total(items)


def test_discount_below_zero_raises():
    items = [CartItem("SKU-1", Decimal("100000"), 1)]
    with pytest.raises(ValueError, match="Discount rate"):
        calculate_cart_total(items, discount_rate=Decimal("-0.05"))


def test_discount_above_max_raises():
    items = [CartItem("SKU-1", Decimal("100000"), 1)]
    with pytest.raises(ValueError, match="Discount rate"):
        calculate_cart_total(items, discount_rate=Decimal("0.6"))
