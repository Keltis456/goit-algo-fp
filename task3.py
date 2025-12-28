import heapq


def dijkstra(graph, start):
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0
    previous = {vertex: None for vertex in graph}

    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, previous


def get_path(previous, start, end):
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    if path[0] == start:
        return path
    return []


def print_results(graph, start, distances, previous):
    print(f"Shortest paths from vertex '{start}':\n")
    print(f"{'Vertex':<10} {'Distance':<10} {'Path'}")
    print("-" * 40)

    for vertex in sorted(graph.keys()):
        if vertex == start:
            print(f"{vertex:<10} {0:<10} {start}")
        elif distances[vertex] == float('infinity'):
            print(f"{vertex:<10} {'∞':<10} No path")
        else:
            path = get_path(previous, start, vertex)
            path_str = " -> ".join(path)
            print(f"{vertex:<10} {distances[vertex]:<10} {path_str}")


if __name__ == "__main__":
    print("=== Task 3: Dijkstra's Algorithm with Binary Heap ===\n")

    graph = {
        'A': {'B': 1, 'C': 4},
        'B': {'A': 1, 'C': 2, 'D': 5},
        'C': {'A': 4, 'B': 2, 'D': 1},
        'D': {'B': 5, 'C': 1, 'E': 3},
        'E': {'D': 3, 'F': 2},
        'F': {'E': 2}
    }

    print("Graph structure (adjacency list with weights):")
    for vertex, edges in graph.items():
        edges_str = ", ".join([f"{v}({w})" for v, w in edges.items()])
        print(f"  {vertex}: {edges_str}")
    print()

    start_vertex = 'A'
    distances, previous = dijkstra(graph, start_vertex)

    print_results(graph, start_vertex, distances, previous)

    print("\n" + "=" * 50)
    print("\nTesting from different start vertex 'D':\n")
    distances2, previous2 = dijkstra(graph, 'D')
    print_results(graph, 'D', distances2, previous2)

