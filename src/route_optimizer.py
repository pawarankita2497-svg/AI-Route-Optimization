# Route Optimization using Dijkstra's Algorithm

locations = [
    "CSMT",
    "Mulund",
    "Thane",
    "Ghatkopar",
    "Vikhroli",
    "Diva"
]

# Approximate demonstration distances in km.
# OSRM will calculate the actual road route separately.

graph = {
    "CSMT": {
        "Mulund": 30,
        "Thane": 34,
        "Ghatkopar": 18,
        "Vikhroli": 24,
        "Diva": 45
    },

    "Mulund": {
        "CSMT": 30,
        "Thane": 5,
        "Ghatkopar": 16,
        "Vikhroli": 10,
        "Diva": 17
    },

    "Thane": {
        "CSMT": 34,
        "Mulund": 5,
        "Ghatkopar": 20,
        "Vikhroli": 14,
        "Diva": 12
    },

    "Ghatkopar": {
        "CSMT": 18,
        "Mulund": 16,
        "Thane": 20,
        "Vikhroli": 8,
        "Diva": 32
    },

    "Vikhroli": {
        "CSMT": 24,
        "Mulund": 10,
        "Thane": 14,
        "Ghatkopar": 8,
        "Diva": 26
    },

    "Diva": {
        "CSMT": 45,
        "Mulund": 17,
        "Thane": 12,
        "Ghatkopar": 32,
        "Vikhroli": 26
    }
}


def optimize_route(start, destination):

    distances = {
        location: float("inf")
        for location in locations
    }

    previous = {
        location: None
        for location in locations
    }

    unvisited = set(locations)

    distances[start] = 0

    while unvisited:

        current = min(
            unvisited,
            key=lambda loc: distances[loc]
        )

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
