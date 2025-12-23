#
#
#
import heapq

#
#
#

def dijkstra(graph, start):

    distances = {vertex: float("infinity") for vertex in graph}
    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)
        if current_distance > distances[current_vertex]:
            continue
        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances


# A -> B (вага 1)
# B -> C (вага 2) -> разом 3
# C -> D (вага 1) -> разом 4
def main():

    graph = {
        "A": {"B": 1, "C": 4},
        "B": {"A": 1, "C": 2, "D": 5},
        "C": {"A": 4, "B": 2, "D": 1},
        "D": {"B": 5, "C": 1},
    }

    start_node = "A"
    shortest_paths = dijkstra(graph, start_node)

    print(f"Найкоротші шляхи від вершини {start_node}:")
    for vertex, distance in shortest_paths.items():
        print(f"До вершини {vertex}: {distance}")

if __name__ == "__main__":
    main()
