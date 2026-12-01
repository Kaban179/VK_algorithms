from importlib import import_module

import pytest


is_tree = import_module("Hometask_7.№2").is_tree


@pytest.mark.parametrize(("graph", "start", "expected"), [
    ([[1], [0]], 0, True),
    ([[1], [0, 2], [1]], 0, True),
    ([[1, 2], [0], [0]], 0, True),
    ([[1], [0, 2], [1, 3], [2]], 2, True),
    ([[]], 0, True),
    ([[], []], 0, False),
    ([[1], [0, 2], [1], []], 0, False),
    ([[1, 2], [0, 2], [0, 1]], 0, False),
    ([[1, 3], [0, 2], [1, 3], [2, 0]], 0, False),
    ([[1, 2, 3], [0, 2], [0, 1], [0]], 0, False),
    ([[1], [0]], 1, True),
    ([[1], [0, 2], [1, 3], [2, 4], [3]], 0, True),
])
def test_is_tree(graph, start, expected):
    assert is_tree(graph, start) is expected
