import json
from .parcel_manager import load_parcels
from .merge_sort import merge_sort_parcels
from .knapsack import knapsack_select
from .graph import WeightedGraph
from .dijkstra import dijkstra, reconstruct_path
from .tsp import nearest_neighbor_tsp

def load_and_plan(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    parcels = load_parcels(data["parcels"])
    capacity, depot = int(data["vehicle_capacity"]), str(data["depot"])
    ordered = merge_sort_parcels(parcels)
    packing = knapsack_select(ordered, capacity)
    graph = WeightedGraph.from_dict(data["road_network"])
    destinations = sorted({p.destination for p in packing["selected"]})
    stops = [depot] + destinations
    for stop in stops:
        if stop not in graph.adjacency:
            raise ValueError(f"Required stop {stop} is absent from road graph.")

    matrix, paths = {}, {}
    for source in stops:
        distances, previous = dijkstra(graph, source)
        matrix[source] = {dest: distances[dest] for dest in stops}
        for dest in stops:
            paths[(source, dest)] = reconstruct_path(previous, source, dest)

    if destinations:
        tour = nearest_neighbor_tsp(matrix, depot)
        route, total = tour["route"], tour["total_distance"]
        legs = [{"from": a, "to": b, "distance": matrix[a][b],
                 "road_path": paths[(a, b)]} for a, b in zip(route, route[1:])]
    else:
        route, total, legs = [depot], 0.0, []

    lines = ["="*58, "                 MINI COURIER PLANNER", "="*58,
             f"Parcels received : {len(parcels)}", f"Vehicle capacity : {capacity} kg",
             "", "PARCEL PRIORITISATION", "-"*58,
             ", ".join(p.parcel_id for p in ordered) or "No parcels",
             "", "OPTIMAL PACKAGE SELECTION (0/1 KNAPSACK)", "-"*58,
             "Selected parcels : " + (", ".join(p.parcel_id for p in packing["selected"]) or "None"),
             f"Total weight     : {packing['total_weight']} kg",
             f"Total value      : {packing['total_value']}",
             "", "DELIVERY ROUTE (DIJKSTRA + NEAREST NEIGHBOR)", "-"*58,
             " -> ".join(route), f"Total route distance: {total:.2f} km",
             "", "ROUTE LEG DETAILS", "-"*58]
    lines += [f"{x['from']} -> {x['to']}: {x['distance']:.2f} km | Road path: {' -> '.join(x['road_path'])}" for x in legs]
    if not legs:
        lines.append("No delivery stops selected.")
    lines += ["", "Nearest Neighbor is an approximation, not an exact TSP solution.", "="*58]
    return {"sorted_parcels": ordered, "packing": packing, "distance_matrix": matrix,
            "route": route, "route_legs": legs, "route_distance": total, "report": "\n".join(lines)}
