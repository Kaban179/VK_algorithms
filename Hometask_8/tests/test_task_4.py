from importlib import import_module

import pytest


Solution = import_module("Hometask_8.№4").Solution


@pytest.mark.parametrize(("nums", "expected"), [
    ([1], 1),
    ([3, 4, 5, 1, 2], 1),
    ([4, 5, 6, 7, 0, 1, 2], 0),
    ([11, 13, 15, 17], 11),
    ([2, 1], 1),
    ([5, 1, 2, 3, 4], 1),
    ([2, 3, 4, 5, 1], 1),
    ([10, 20, 30, 5, 7], 5),
    ([-5, -4, -3, -8, -7], -8),
    ([0, 1, 2, 3, 4], 0),
    ([6, 7, 8, 1, 2, 3, 4, 5], 1),
    ([100, 200, -10, 0, 50], -10),
])
def test_find_min(nums, expected):
    assert Solution().findMin(nums) == expected
