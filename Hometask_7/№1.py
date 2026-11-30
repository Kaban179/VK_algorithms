from typing import List


def has_cycle(graph):
    visited = set()

    # Перебираем все вершины, учитываем вариант что граф может быть несвязным
    for vertex in range(len(graph)):
        if vertex not in visited:
            if dfs(graph, vertex, None, visited):
                return True

    return False


def dfs(graph, vertex, parent, visited):
    visited.add(vertex)

    for neighbor in graph[vertex]:
        if neighbor != parent:

            # Если сосед уже посещён и не является родителем значит существует цикл
            if neighbor in visited:
                return True

            # Иначе продолжаем обход в глубину.
            if dfs(graph, neighbor, vertex, visited):
                return True

    return False
