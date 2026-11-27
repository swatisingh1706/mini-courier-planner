# System Design

The application receives parcel data, vehicle capacity, a depot and a weighted road network. It validates inputs, orders parcels by deadline and priority using Merge Sort, selects a value-maximising feasible subset using 0/1 Knapsack, computes shortest road distances using repeated Dijkstra runs, and orders unique selected destinations with Nearest Neighbor TSP approximation.

## Data structures
- Parcel: ID, weight, priority, deadline, value, destination.
- Road graph: undirected adjacency list; edge weight is distance in km.
- Distance matrix: shortest road distance between each required stop.

## Important modelling choice
Sorting reports urgency, while Knapsack maximises total parcel value under capacity. This keeps the two algorithmic tasks distinct and explicit. Nearest Neighbor is heuristic and is not guaranteed to produce the globally optimal tour.
