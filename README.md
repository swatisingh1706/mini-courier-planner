# Mini Courier Planner

Python implementation for the DAA (ETCCDA302) capstone. Integrates Merge Sort, 0/1 Knapsack DP, Dijkstra shortest paths and Nearest Neighbor TSP approximation.

## Run
Python 3.10+ recommended.
```bash
python main.py
python -m unittest discover -s tests -v
python -m benchmarks.benchmark
```
Install chart dependency with `pip install -r requirements.txt`.

## Model assumptions
- Lower priority number means more urgent (1 is highest).
- Parcels have positive integer weights, positive values and `HH:MM` deadlines.
- Knapsack maximises parcel value under vehicle capacity; urgency ordering is reported separately.
- Road graph is undirected with non-negative distances in kilometres.
- Dijkstra computes shortest road distances; Nearest Neighbor orders unique selected destinations and returns to depot. It is an approximation, not an optimal TSP guarantee.
- Repeated Dijkstra builds the distance matrix between required stops.

## Complexity
Merge Sort: O(n log n) time, O(n) auxiliary space.
0/1 Knapsack: O(nW) time and O(nW) space.
Dijkstra with heap: O((V+E) log V).
Repeated Dijkstra for k required stops: O(k(V+E) log V).
Nearest Neighbor: O(k^2) time.

Capture actual screenshots and generate benchmark data on the machine used for submission. Do not invent runtime measurements.
