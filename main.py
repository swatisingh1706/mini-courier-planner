
import json
import tempfile
from pathlib import Path
from datetime import datetime

from src.courier_planner import load_and_plan


def get_int(prompt, minimum=0):
    while True:
        try:
            value = int(input(prompt))
            if value < minimum:
                print(f"Please enter a value greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter an integer.")


def get_float(prompt, minimum=0):
    while True:
        try:
            value = float(input(prompt))
            if value < minimum:
                print(f"Please enter a value greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def collect_input():
    print("\n========== MINI COURIER PLANNER ==========\n")

    # Vehicle details
    vehicle_capacity = get_int("Enter vehicle capacity: ", 1)
    depot = get_text("Enter depot name: ")

    # Parcel details
    parcels = []
    parcel_count = get_int("\nEnter number of parcels: ", 1)

    print("\n--- Enter Parcel Details ---")

    parcel_ids = set()

    for i in range(parcel_count):
        print(f"\nParcel {i + 1}")

        while True:
            parcel_id = get_text("Parcel ID: ")
            if parcel_id not in parcel_ids:
                parcel_ids.add(parcel_id)
                break
            print("Parcel ID already exists. Enter a unique ID.")

        weight = get_int("Weight: ", 1)
        priority = get_int("Priority: ", 1)

        while True:
            deadline = get_text("Deadline (HH:MM): ")
            try:
                datetime.strptime(deadline, "%H:%M")
                break
            except ValueError:
                print("Enter deadline in HH:MM format, e.g. 10:30.")

        value = get_int("Value: ", 0)
        destination = get_text("Destination: ")

        parcels.append({
            "parcel_id": parcel_id,
            "weight": weight,
            "priority": priority,
            "deadline": deadline,
            "value": value,
            "destination": destination
        })

    # Delivery locations
    print("\n--- Delivery Locations ---")

    location_count = get_int(
        "Enter total number of locations (including depot): ", 2
    )

    vertices = [depot]

    while len(vertices) < location_count:
        location = get_text(
            f"Enter location {len(vertices) + 1}: "
        )

        if location in vertices:
            print("Location already exists. Enter a different name.")
        else:
            vertices.append(location)

    # Validate parcel destinations
    for parcel in parcels:
        if parcel["destination"] not in vertices:
            raise ValueError(
                f"Destination '{parcel['destination']}' is not in the location list."
            )

    # Road network
    print("\n--- Road Network ---")

    edge_count = get_int("Enter number of road connections: ", 1)
    edges = []

    for i in range(edge_count):
        print(f"\nRoad connection {i + 1}")

        while True:
            source = get_text("From location: ")
            destination = get_text("To location: ")

            if source not in vertices or destination not in vertices:
                print("Both locations must exist in the location list.")
                continue

            if source == destination:
                print("A location cannot connect to itself.")
                continue

            break

        distance = get_float("Distance: ", 0)

        edges.append([source, destination, distance])

    return {
        "vehicle_capacity": vehicle_capacity,
        "depot": depot,
        "parcels": parcels,
        "road_network": {
            "vertices": vertices,
            "edges": edges
        }
    }


if __name__ == "__main__":
    try:
        user_data = collect_input()

        # Pass user-entered data to the existing planner
        # through a temporary JSON file.
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "user_input.json"

            input_path.write_text(
                json.dumps(user_data, indent=4),
                encoding="utf-8"
            )

            result = load_and_plan(input_path)
            print("\n========== FINAL PLANNING REPORT ==========\n")
            print(result["report"])

    except (ValueError, KeyError) as error:
        print(f"\nInput or planning error: {error}")

    except Exception as error:
        print(f"\nUnexpected error: {error}")
        print("Please check the entered data and existing planner implementation.")
