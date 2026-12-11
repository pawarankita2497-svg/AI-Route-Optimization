# Route Optimization using Dijkstra's Algorithm

locations = ["A", "B", "C"]

# Distance between delivery locations (km)
graph = {
    "A": {"B": 5, "C": 15},
    "B": {"A": 5, "C": 10},
    "C": {"A": 15, "B": 10}
}


def optimize_route(start, destination):
    distances = {location: float("inf") for location in locations}
    previous = {location: None for location in locations}
    unvisited = set(locations)

    distances[start] = 0

    while unvisited:
        current = min(unvisited, key=lambda loc: distances[loc])

        if distances[current] == float("inf"):
            break

        unvisited.remove(current)

        if current == destination:
            break

        for neighbor, distance in graph[current].items():
            if neighbor in unvisited:
                new_distance = distances[current] + distance

                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = current

    if distances[destination] == float("inf"):
        return [], float("inf")

    route = []
    current = destination

    while current is not None:
        route.append(current)
        current = previous[current]

    route.reverse()

    return route, distances[destination]