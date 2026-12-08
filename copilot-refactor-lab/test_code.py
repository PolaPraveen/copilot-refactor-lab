import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([3, 2, 1], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([4, 1, 3, 1, 2], [1, 1, 2, 3, 4]),
        ([-3, 2, -1, 0], [-3, -1, 0, 2]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_returns_same_list_object():
    values = [3, 1, 2]
    assert bubble_sort(values) is values


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], 0),
        ([1], 1),
        ([1, 2, 3], 14),
        ([3, 4], 25),
        ([-2, -3], 13),
        ([0, 0, 0], 0),
    ],
)
def test_sum_of_squares(values, expected):
    assert sum_of_squares(values) == expected
    