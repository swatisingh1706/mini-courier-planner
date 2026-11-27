# Test Cases

| Case | Expected result |
|---|---|
| Different parcel deadlines | Earlier deadline sorted first |
| Same deadline | Smaller priority number first |
| Knapsack exact capacity | Feasible highest-value combination selected |
| No parcel fits | Empty selection, value zero |
| Negative road edge | Rejected |
| Shortest path has intermediate vertex | Reconstructed path includes it |
| Multiple parcels at same destination | Destination visited once |
| No selected parcels | Route is depot only |
| Disconnected required destination | Planner reports no reachable route |

Run: `python -m unittest discover -s tests -v`
