"""Tiny sandbox service used for Service Recovery Agent live PR acceptance."""


def normalize_discount(discount):
    """Convert a user supplied discount to an integer amount."""

    return int(discount)


def calculate_total(price, quantity, discount):
    """Return the total after applying a flat discount amount."""

    subtotal = price * quantity
    normalized_discount = normalize_discount(discount)
    return subtotal - normalized_discount
