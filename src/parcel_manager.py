from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class Parcel:
    parcel_id: str
    weight: int
    priority: int
    deadline: str
    value: int
    destination: str

    @classmethod
    def from_dict(cls, row):
        required = {"parcel_id", "weight", "priority", "deadline", "value", "destination"}
        missing = required - row.keys()
        if missing:
            raise ValueError(f"Missing parcel fields: {sorted(missing)}")
        p = cls(str(row["parcel_id"]), int(row["weight"]), int(row["priority"]),
                str(row["deadline"]), int(row["value"]), str(row["destination"]))
        if not p.parcel_id or not p.destination or min(p.weight, p.priority, p.value) <= 0:
            raise ValueError("Parcel ID/destination must be non-empty and weight/priority/value positive.")
        try:
            datetime.strptime(p.deadline, "%H:%M")
        except ValueError as exc:
            raise ValueError(f"Invalid deadline for {p.parcel_id}; expected HH:MM.") from exc
        return p

def load_parcels(rows):
    parcels = [Parcel.from_dict(row) for row in rows]
    ids = [p.parcel_id for p in parcels]
    if len(ids) != len(set(ids)):
        raise ValueError("Parcel IDs must be unique.")
    return parcels
