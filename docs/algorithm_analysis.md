# Algorithm Analysis

| Algorithm | Time | Space |
|---|---|---|
| Merge Sort | O(n log n) | O(n) |
| 0/1 Knapsack | O(nW) | O(nW) |
| Dijkstra with binary heap | O((V+E) log V) | O(V+E) |
| Repeated Dijkstra for k sources | O(k(V+E) log V) | O(kV) for matrix |
| Nearest Neighbor | O(k^2) | O(k) |

n = parcels, W = integer vehicle capacity, V = vertices, E = edges, k = required delivery stops. Knapsack is pseudo-polynomial in W. Dijkstra requires non-negative edge weights. Nearest Neighbor is an approximation heuristic.
