from importlib import import_module

import pytest


dijkstra = import_module("Hometask_7.№3").dijkstra


@pytest.mark.parametrize(("graph", "start", "expected"), [
    ({"A": {}}, "A", {"A": 0}),
    ({"A": {"B": 4}, "B": {}}, "A", {"A": 0, "B": 4}),
    ({"A": {"B": 2, "C": 7}, "B": {"C": 1}, "C": {}}, "A", {"A": 0, "B": 2, "C": 3}),
    ({"A": {"B": 1, "C": 5}, "B": {"C": 1}, "C": {}}, "A", {"A": 0, "B": 1, "C": 2}),
    ({"A": {"B": 0}, "B": {"C": 3}, "C": {}}, "A", {"A": 0, "B": 0, "C": 3}),
    ({"A": {"B": 2}, "B": {"A": 2, "C": 5}, "C": {"B": 5}}, "C", {"A": 7, "B": 5, "C": 0}),
    ({"A": {"B": 3, "C": 10}, "B": {"C": 2, "D": 8}, "C": {"D": 1}, "D": {}}, "A", {"A": 0, "B": 3, "C": 5, "D": 6}),
    ({"A": {}, "B": {"A": 4}}, "B", {"A": 4, "B": 0}),
    ({"A": {"B": 1, "C": 1}, "B": {"D": 1}, "C": {"D": 1}, "D": {}}, "A", {"A": 0, "B": 1, "C": 1, "D": 2}),
    ({"A": {"B": 2}, "B": {"C": 2}, "C": {"D": 2}, "D": {}, "E": {"A": 1}}, "E", {"A": 1, "B": 3, "C": 5, "D": 7, "E": 0}),
    ({"A": {"B": 5, "C": 2}, "B": {"D": 1}, "C": {"B": 1, "D": 8}, "D": {}}, "A", {"A": 0, "B": 3, "C": 2, "D": 4}),
    ({"A": {"B": 3, "C": 8}, "B": {"C": 2, "D": 7}, "C": {"D": 1}, "D": {}}, "B", {"A": float("inf"), "B": 0, "C": 2, "D": 3}),
])
def test_dijkstra(graph, start, expected):
    assert dijkstra(graph, start) == expected
