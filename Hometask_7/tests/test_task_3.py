from importlib import import_module

import pytest


Solution = import_module("Hometask_7.№3").Solution


@pytest.mark.parametrize(("graph", "start", "expected"), [
    ([], 0, []),
    ([[]], 0, [0]),
    ([[(1, 4)], [], []], 0, [0, 4, float("inf")]),
    ([[(1, 2), (2, 7)], [(2, 1)], []], 0, [0, 2, 3]),
    ([[(1, 1), (2, 5)], [(2, 1)], []], 0, [0, 1, 2]),
    ([[(1, 0)], [(2, 3)], []], 0, [0, 0, 3]),
    ([[(1, 2)], [(0, 2), (2, 5)], [(1, 5)]], 2, [7, 5, 0]),
    ([[(1, 3), (2, 10)], [(2, 2), (3, 8)], [(3, 1)], []], 0, [0, 3, 5, 6]),
    ([[], [(0, 4)]], 1, [4, 0]),
    ([[(1, 1), (2, 1)], [(3, 1)], [(3, 1)], []], 0, [0, 1, 1, 2]),
    ([[(1, 2)], [(2, 2)], [(3, 2)], [], [(0, 1)]], 4, [1, 3, 5, 7, 0]),
    ([[(1, 5), (2, 2)], [(3, 1)], [(1, 1), (3, 8)], []], 0, [0, 3, 2, 4]),
])
def test_shortest_paths(graph, start, expected):
    actual = Solution().shortestPaths(graph, start)
    assert actual == expected
