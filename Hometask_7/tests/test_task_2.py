from importlib import import_module

import pytest


Solution = import_module("Hometask_7.№2").Solution


@pytest.mark.parametrize(("n", "edges", "expected"), [
    (1, [], True),
    (2, [[0, 1]], True),
    (3, [[0, 1], [1, 2]], True),
    (4, [[0, 1], [0, 2], [0, 3]], True),
    (5, [[0, 1], [1, 2], [1, 3], [3, 4]], True),
    (3, [[0, 1]], False),
    (4, [[0, 1], [2, 3]], False),
    (3, [[0, 1], [1, 2], [2, 0]], False),
    (4, [[0, 1], [1, 2], [2, 0]], False),
    (2, [[0, 0]], False),
    (2, [], False),
    (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], True),
])
def test_valid_tree(n, edges, expected):
    assert Solution().validTree(n, edges) is expected
