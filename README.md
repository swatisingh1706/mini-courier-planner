# Mini Courier Planner

A Python-based courier planning system that combines sorting, dynamic programming, and graph algorithms to plan parcel selection and delivery routes.

## Overview

Mini Courier Planner is designed to simulate the planning process for a courier service. It accepts parcel information, selects parcels within a vehicle's weight capacity, and calculates a delivery route using graph-based algorithms.

The project integrates four major algorithmic components:

- **Merge Sort** – sorts parcels according to their delivery priority.
- **0/1 Knapsack (Dynamic Programming)** – selects a combination of parcels that maximizes total value without exceeding the vehicle's capacity.
- **Dijkstra's Algorithm** – finds shortest paths between delivery locations in a weighted graph.
- **Nearest Neighbor (TSP Approximation)** – constructs a delivery tour by repeatedly visiting the nearest unvisited location and returning to the depot.

## Features

- Parcel prioritization based on deadline and priority information.
- Capacity-constrained parcel selection.
- Weighted graph representation of delivery locations.
- Shortest-path calculation with route reconstruction.
- Approximate delivery tour generation.
- Runtime measurement of individual algorithmic components.
- Unit tests for core algorithm functionality.

## Technologies Used

- Python 3
- JSON for sample input data
- CSV for benchmark results
- Matplotlib for benchmark charts

## Project Structure

```text
mini-courier-planner/
│
├── main.py
├── requirements.txt
├── README.md
│
├── data/
│   └── sample_input.json
│
├── src/
│   ├── __init__.py
│   ├── courier_planner.py
│   ├── merge_sort.py
│   ├── knapsack.py
│   ├── graph.py
│   └── dijkstra.py
│
├── benchmarks/
│   ├── benchmark.py
│   ├── results.csv
│   └── charts/
│
├── tests/
│   └── test_algorithms.py
│
├── docs/
│   ├── system_design.md
│   ├── algorithm_analysis.md
│   └── test_cases.md
│
└── screenshots/
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/swatisingh1706/mini-courier-planner.git
cd mini-courier-planner
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
python main.py
```

The application processes the sample parcel dataset and displays the parcel prioritization, selected parcels, delivery route, and route distance.

## Running Tests

Run the unit test suite using:

```bash
python -m unittest discover -s tests -v
```

The test suite covers the implemented sorting, knapsack, shortest-path, negative-edge validation, and route-planning functionality.

## Performance Benchmarking

Run the benchmark script:

```bash
python -m benchmarks.benchmark
```

The script records execution times for the implemented algorithmic components and saves the measured results in:

```text
benchmarks/results.csv
```

Generated benchmark charts are stored in:

```text
benchmarks/charts/
```

Execution times depend on the machine and runtime environment. The CSV contains measured observations rather than theoretical complexity values.

## Algorithm Complexity

| Algorithm | Time Complexity | Purpose |
|---|---|---|
| Merge Sort | O(n log n) | Parcel sorting |
| 0/1 Knapsack DP | O(n × W) | Capacity-based parcel selection |
| Dijkstra (binary heap) | O((V + E) log V) | Shortest-path calculation |
| Nearest Neighbor TSP | O(V²) | Approximate delivery tour |

Here, `n` is the number of parcels, `W` is the capacity parameter used by the knapsack implementation, `V` is the number of graph vertices, and `E` is the number of graph edges.

## Author

**Swati Singh**