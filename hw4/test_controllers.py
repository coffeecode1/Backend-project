import pytest

from controllers import operation

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (67, 1337, 1404),
        (7, -6, 1),
        (7, 8, 15),
        (-1, -100, -101)
    ],
)
def test_operation(a: int, b: int, expected: int) -> None:
    received = operation(a, b)
    assert received == expected