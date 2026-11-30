from importlib import import_module

import pytest


Solution = import_module("Hometask_7.№4").Solution


@pytest.mark.parametrize(("graph", "expected"), [
    ([], True),
    ([[]], True),
    ([[1], [0]], True),
    ([[1, 2], [0, 2], [0, 1]], False),
    ([[1], [0, 3], [3], [1, 2]], True),
    ([[1, 2], [0, 2], [0, 1]], False),
    ([[1], [0], [3], [2]], True),
    ([[1, 3], [0, 2], [1, 3], [0, 2]], True),
    ([[1, 2, 3], [0], [0], [0]], True),
    ([[1, 2], [0, 2], [0, 1], [4], [3]], False),
    ([[], [2], [1, 3], [2]], True),
    ([[1, 2], [0, 2], [0, 1, 3], [2]], False),
])
def test_is_bipartite(graph, expected):
    assert Solution().isBipartite(graph) is expected
