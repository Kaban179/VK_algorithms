# Домашнее задание 7

## Задачи и ссылки

1. Поиск цикла в ориентированном графе — близкая задача [LeetCode 207: Course Schedule](https://leetcode.com/problems/course-schedule/). Метод `hasCycle(graph)` принимает список смежности, где вершины нумеруются от `0` до `len(graph) - 1`.
2. Проверка, является ли граф деревом — [LeetCode 261: Graph Valid Tree](https://leetcode.com/problems/graph-valid-tree/). Метод `validTree(n, edges)`.
3. Кратчайшие пути от заданной вершины до всех остальных алгоритмом Дейкстры — близкая задача [LeetCode 743: Network Delay Time](https://leetcode.com/problems/network-delay-time/). Метод `shortestPaths(graph, start)` принимает взвешенный список смежности в формате `graph[u] = [(v, weight), ...]`; недостижимые вершины обозначаются `float('inf')`.
4. Проверка двудольности неориентированного графа — [LeetCode 785: Is Graph Bipartite?](https://leetcode.com/problems/is-graph-bipartite/). Метод `isBipartite(graph)` принимает список смежности.

Для тестов предполагаются простые графы без параллельных рёбер; веса в задаче 3 неотрицательные.

## Тесты

Из корня репозитория: `python -m pytest Hometask_7/tests`

Первый аплоад файлов и тестов может быть выполнен нейросетью для удобства. Нейросети для решения задач нигде не используются.
