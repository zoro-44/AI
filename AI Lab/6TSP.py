def tspneig(distance):
    n = len(distance)
    visited = [False] * n
    path = [0]
    total_cost = 0
    visited[0] = True
    current_city = 0
    for _ in range(n - 1):
        nearest = None
        min_dist = float('inf')
        for city in range(n):
            if not visited[city] and distance[current_city][city] < min_dist:
                min_dist = distance[current_city][city]
                nearest = city
        visited[nearest] = True
        path.append(nearest)
        total_cost += min_dist
        current_city = nearest
    total_cost += distance[current_city][0]
    path.append(0)
    return path, total_cost
distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [30, 25, 30, 0]
]
path, cost = tspneig(distance)
print("Path:", path)
print("Cost:", cost)
