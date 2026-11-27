def nearest_neighbor_tsp(distance_matrix, start):
    """Nearest Neighbor heuristic; visits each stop once and returns to depot."""
    if start not in distance_matrix:
        raise ValueError(f"Start {start} is not in distance matrix.")
    unvisited = set(distance_matrix) - {start}
    route, current, total = [start], start, 0.0
    while unvisited:
        options = [(distance_matrix[current].get(v, float("inf")), v) for v in unvisited]
        distance, nxt = min(options)
        if distance == float("inf"):
            raise ValueError(f"No reachable remaining stop from {current}.")
        total += distance
        route.append(nxt)
        unvisited.remove(nxt)
        current = nxt
    if len(route) > 1:
        back = distance_matrix[current].get(start, float("inf"))
        if back == float("inf"):
            raise ValueError(f"No return path from {current} to {start}.")
        total += back
        route.append(start)
    return {"route": route, "total_distance": total}
