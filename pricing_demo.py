"""Tiny pricing helper used to demonstrate Twinge's verdicts."""


def bulk_discount(price, quantity, pct):
    """Return the total after a bulk discount of pct percent.

    The discount is capped at 50 percent and never negative.
    """
    pct = max(0, min(pct, 50))
    return round(price * quantity * (1 - pct / 100), 2)
