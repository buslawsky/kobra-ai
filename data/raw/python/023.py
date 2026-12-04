"""Find shortest routes in a small weighted, undirected graph."""
import heapq
from math import inf

Graph = dict[str, dict[str, float]]


def shortest_paths(graph: Graph, start: str) -> tuple[dict[str, float], dict[str, str | None]]:
    if start not in graph:
        raise ValueError(f"unknown start node: {start}")
    distances = {node: inf for node in graph}
    previous: dict[str, str | None] = {node: None for node in graph}
    distances[start] = 0
    queue: list[tuple[float, str]] = [(0, start)]

    while queue:
        distance, node = heapq.heappop(queue)
        if distance != distances[node]:
            continue
        for neighbor, cost in graph[node].items():
            if cost < 0:
                raise ValueError("Dijkstra's algorithm requires non-negative costs")
            candidate = distance + cost
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = node
                heapq.heappush(queue, (candidate, neighbor))
    return distances, previous


def build_route(previous: dict[str, str | None], destination: str) -> list[str]:
    route: list[str] = []
    current: str | None = destination
    while current is not None:
        route.append(current)
        current = previous[current]
    return list(reversed(route))


if __name__ == "__main__":
    roads = {
        "Library": {"Park": 4, "Museum": 7},
        "Park": {"Library": 4, "Museum": 2, "Cafe": 5},
        "Museum": {"Library": 7, "Park": 2, "Cafe": 3},
        "Cafe": {"Park": 5, "Museum": 3},
    }
    distances, parents = shortest_paths(roads, "Library")
    print("Route:", " -> ".join(build_route(parents, "Cafe")))
    print("Distance:", distances["Cafe"])
