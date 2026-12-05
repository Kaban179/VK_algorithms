from importlib import import_module

import pytest


Solution = import_module("Hometask_8.№1").Solution


@pytest.mark.parametrize(("nums", "k", "expected"), [
    ([1, 2, 3, 4], 2, 7),
    ([-1, -2, -3], 2, -3),
    ([5], 1, 5),
    ([1, 2, 3], 3, 6),
    ([2, -1, 5, -2, 4], 2, 4),
    ([4, -1, 2, 1, -5], 3, 5),
    ([0, 0, 0, 0], 2, 0),
    ([8, -3, 6, 1], 1, 8),
    ([-5, 4, -1, 7, -2], 3, 10),
    ([3, -2, 5, -1, 6], 4, 8),
    ([2, 2, 2, 2, 2], 3, 6),
    ([-8, -3, -6, -2], 2, -8),
])
def test_max_subarray_sum(nums, k, expected):
    assert Solution().maxSubarraySum(nums, k) == expected
