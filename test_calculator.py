from calculator import add


def test_add_positive_numbers():
    assert add(3, 5) == 8


def test_add_zeros():
    assert add(0, 0) == 0


def test_add_negative_numbers():
    assert add(-2, -3) == -5


def test_add_mixed_sign():
    assert add(-1, 4) == 3


if __name__ == "__main__":
    test_add_positive_numbers()
    test_add_zeros()
    test_add_negative_numbers()
    test_add_mixed_sign()
    print("All tests passed.")
