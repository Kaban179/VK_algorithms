from typing import List
from collections import deque


def is_bipartite(graph):
    n = len(graph)
    colors = [0] * n

    def bfs(start):
        queue = deque([start])
        colors[start] = 1

        while queue:
            node = queue.popleft()

            for neighbor in graph[node]:
                if colors[neighbor] == 0:
                    colors[neighbor] = -colors[node]
                    queue.append(neighbor)
                elif colors[neighbor] == colors[node]:
                    return False

        return True

# Перебираем все вершинуы
    for i in range(n):
        if colors[i] == 0:
            if not bfs(i):
                return False

    return True


# Обоснование корректности:
# Граф является двудольным когда его вершины можно раскрасить в два цвета так, чтобы любые соседние вершины имели разные цвета.
#Мы это и делаем. проходим и красим соседей в другой цвет. Если сосед покрашен в тот же, значит граф не двудольный
