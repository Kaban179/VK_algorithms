from importlib import import_module

import pytest


Solution = import_module("Hometask_8.№3").Solution


@pytest.mark.parametrize(("nums", "expected"), [
    ([0, 1], 2),
    ([0, 1, 0], 2),
    ([0, 0, 1], 2),
    ([1, 1, 0, 0], 4),
    ([0, 0, 0], 0),
    ([1, 1, 1], 0),
    ([0, 1, 0, 1, 0, 1], 6),
    ([0, 0, 1, 0, 1, 1, 0], 6),
    ([1], 0),
    ([0], 0),
    ([1, 0, 1, 0, 1], 4),
    ([0, 1, 1, 0, 1, 0, 0], 6),
])
def test_find_max_length(nums, expected):
    assert Solution().findMaxLength(nums) == expected
