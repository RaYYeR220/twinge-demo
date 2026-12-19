from pricing_demo import bulk_discount


def test_bulk_discount_returns_number():
    assert isinstance(bulk_discount(10.0, 3, 60), float)


def test_bulk_discount_basic():
    assert bulk_discount(10.0, 2, 10) == 18.0
