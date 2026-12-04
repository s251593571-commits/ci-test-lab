from calculator import multiply


def test_multiply_positive_numbers():
    assert multiply(2, 3) == 6


def test_multiply_negative_numbers():
    assert multiply(-2, 3) == -6


def test_multiply_zero():
    assert multiply(5, 0) == 0


def test_multiply_two_negative_numbers():
    assert multiply(-2, -3) == 6


def test_multiply_decimal_numbers():
    assert multiply(2.5, 2) == 5.0
