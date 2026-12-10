DISTANCES = {
    ("A", "B"): 10,
    ("A", "C"): 15,
    ("B", "C"): 35
}

def get_distance(a, b):
    return DISTANCES.get(
        (a, b),
        DISTANCES.get((b, a), float("inf"))
    )

def optimize_route(start, destination):
    locations = ["A", "B", "C"]

    possible_routes = [[start, destination]]

    for location in locations:
        if location != start and location != destination:
            possible_routes.append([start, location, destination])

    best_route = min(
        possible_routes,
        key=lambda route: sum(
            get_distance(route[i], route[i + 1])
            for i in range(len(route) - 1)
        )
    )

    total_distance = sum(
        get_distance(best_route[i], best_route[i + 1])
        for i in range(len(best_route) - 1)
    )

    return best_route, total_distance