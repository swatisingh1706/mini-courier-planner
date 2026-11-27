from pathlib import Path
from src.courier_planner import load_and_plan

if __name__ == "__main__":
    path = Path(__file__).parent / "data" / "sample_input.json"
    print(load_and_plan(path)["report"])
