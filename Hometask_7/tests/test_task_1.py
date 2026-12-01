from importlib import import_module

import pytest


has_cycle = import_module("Hometask_7.№1").has_cycle


@pytest.mark.parametrize(("graph", "expected"), [
    ([], False),
    ([[]], False),
    ([[1], [0]], False),
    ([[1], [0, 2], [1]], False),
    ([[1, 2], [0], [0]], False),
    ([[1, 2], [0, 2], [0, 1]], True),
    ([[1], [0, 2], [1, 3], [2]], False),
    ([[1, 2], [0, 2], [0, 1, 3], [2]], True),
    ([[], [2, 3], [1, 3], [1, 2]], True),
    ([[0]], True),
    ([[1], [0], [3], [2]], False),
    ([[1, 2], [0, 2, 3], [0, 1, 3], [1, 2]], True),
])
def test_has_cycle(graph, expected):
    assert has_cycle(graph) is expected
