class WeightedGraph:
    """Undirected weighted graph stored as an adjacency list."""
    def __init__(self):
        self.adjacency = {}

    def add_vertex(self, vertex):
        if not vertex:
            raise ValueError("Vertex cannot be empty.")
        self.adjacency.setdefault(vertex, {})

    def add_edge(self, u, v, distance):
        distance = float(distance)
        if distance < 0:
            raise ValueError("Dijkstra cannot process negative edge weights.")
        self.add_vertex(u); self.add_vertex(v)
        self.adjacency[u][v] = distance
        self.adjacency[v][u] = distance

    @classmethod
    def from_dict(cls, data):
        graph = cls()
        for v in data.get("vertices", []):
            graph.add_vertex(str(v))
        for edge in data.get("edges", []):
            if len(edge) != 3:
                raise ValueError("Each edge must be [source, destination, distance].")
            graph.add_edge(str(edge[0]), str(edge[1]), edge[2])
        return graph
