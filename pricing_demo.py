"""Tiny pricing helper used to demonstrate Twinge's verdicts."""


def bulk_discount(price, quantity, pct):
    """Return the total after a bulk discount of pct percent."""
    return round(price * quantity * (1 - pct / 100), 2)
