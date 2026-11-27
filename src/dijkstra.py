import heapq

def dijkstra(graph, source):
    if source not in graph.adjacency:
        raise ValueError(f"Unknown source: {source}")
    dist = {v: float("inf") for v in graph.adjacency}
    previous = {v: None for v in graph.adjacency}
    dist[source] = 0.0
    heap = [(0.0, source)]
    while heap:
        current_dist, u = heapq.heappop(heap)
        if current_dist != dist[u]:
            continue
        for v, weight in graph.adjacency[u].items():
            candidate = current_dist + weight
            if candidate < dist[v]:
                dist[v], previous[v] = candidate, u
                heapq.heappush(heap, (candidate, v))
    return dist, previous

def reconstruct_path(previous, source, destination):
    if source not in previous or destination not in previous:
        raise ValueError("Unknown source or destination.")
    path, node = [], destination
    while node is not None:
        path.append(node)
        if node == source:
            return list(reversed(path))
        node = previous[node]
    return []
