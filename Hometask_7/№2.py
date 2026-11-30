from typing import List
from collections import deque


def is_tree(graph, start):
    visited = {start}
    queue = deque([start])
    parent = {start: None}

    while queue:
        vertex = queue.popleft()
        for neighbor in graph[vertex]:

            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                parent[neighbor] = vertex

            else:
                if parent[vertex] != neighbor:
                    return False
                    
    return len(visited) == len(graph)


# ГраФ является деревом, когда в нем нет циклов и в нем только одна компонента связности
