from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


@dataclass(frozen=True)
class CartItem:
    sku: str
    unit_price: Decimal
    quantity: int


def calculate_cart_total(
    items: list[CartItem],
    discount_rate: Decimal = Decimal("0"),
    free_shipping_threshold: Decimal = Decimal("500000"),
    shipping_fee: Decimal = Decimal("30000"),
) -> Decimal:
    if not items:
        return Decimal("0.00")

    subtotal = Decimal("0")
    for item in items:
        if item.unit_price < 0 or item.quantity <= 0:
            raise ValueError(f"Invalid item data for SKU {item.sku}")
        subtotal += item.unit_price * item.quantity

    if discount_rate < 0 or discount_rate > Decimal("0.5"):
        raise ValueError("Discount rate must be between 0 and 0.5")

    if discount_rate > 0:
        discounted_subtotal = subtotal * (Decimal("1") - discount_rate)
    else:
        discounted_subtotal = subtotal

    if discounted_subtotal >= free_shipping_threshold:
        shipping = Decimal("0")
    else:
        shipping = shipping_fee

    total = discounted_subtotal + shipping
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
