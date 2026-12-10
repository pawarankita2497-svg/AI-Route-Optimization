# AI Route Optimization - Improved Version

import itertools

# Distance between delivery locations (in KM)
distances = {
    ("A", "B"): 5,
    ("B", "C"): 7,
    ("A", "C"): 9,
    ("A", "D"): 12,
    ("B", "D"): 4,
    ("C", "D"): 6,
}

# Helper: A->B ho ya B->A, dono ka distance nikale
def get_distance(start, end):
    if (start, end) in distances:
        return distances[(start, end)]
    elif (end, start) in distances:
        return distances[(end, start)]
    else:
        return float("inf")

def calculate_total(route):
    total = 0
    for i in range(len(route) - 1):
        total += get_distance(route[i], route[i+1])
    return total

# Test 1: Akanksha wala purana test
print("AI Route Optimization")
print("---------------------")

locations = ["A", "B", "C", "D"]
start_point = "A"

# Baaki saare points ke saare possible combinations try karo
# Yehi asli Optimization hai - Brute Force
other_points = [x for x in locations if x != start_point]

best_route = None
shortest_distance = float("inf")

for perm in itertools.permutations(other_points):
    route = [start_point] + list(perm)
    total = calculate_total(route)
    print(f"Route: {' -> '.join(route)} = {total} KM")
    if total < shortest_distance:
        shortest_distance = total
        best_route = route

print("\nFinal Optimized Route:")
print("Route:", " -> ".join(best_route))
print("Total Distance:", shortest_distance, "KM")