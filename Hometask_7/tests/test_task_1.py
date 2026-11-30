from importlib import import_module

import pytest


Solution = import_module("Hometask_7.№1").Solution


@pytest.mark.parametrize(("graph", "expected"), [
    ([], False),
    ([[]], False),
    ([[0]], True),
    ([[1], []], False),
    ([[1], [0]], True),
    ([[1], [2], []], False),
    ([[1], [2], [0]], True),
    ([[1, 2], [3], [3], []], False),
    ([[1, 2], [2], [0]], True),
    ([[], [2], [1]], True),
    ([[1], [], [3], [2]], True),
    ([[1], [2], [], [4], [3]], True),
])
def test_has_cycle(graph, expected):
    assert Solution().hasCycle(graph) is expected
