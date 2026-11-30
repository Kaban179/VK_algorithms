from typing import List, Tuple
import heapq


def dijkstra(graph, start):
    distances = {vertex: float('inf') for vertex in graph}
    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(
            priority_queue
        )
        if current_distance > distances[current_vertex]:
            continue

        # Перебираем соседей текущей вершины.
        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances


# Приоритетная очередь позволяет каждый раз выбирать твершину с минимальным текущим расстоянием.
# это гарантирует,что найденное при обработке вершины расстояние кратчайшее
#
# Временная сложность: O((V + E) log V).
# Инициализация расстояний занимает O(V).
# Перебор рёбер занимает O(E).
# Добавление и извлечение элементов из кучи
# занимают O(log V) для простого графа.


# Пространственная сложность: O(V + E),
# поскольку словарь расстояний хранит V элементов,
# а очередь может содержать до O(E) записей.

print(dijkstra(graph, 'A'))
