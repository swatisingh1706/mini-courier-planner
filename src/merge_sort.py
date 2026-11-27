from datetime import datetime

def _key(parcel):
    t = datetime.strptime(parcel.deadline, "%H:%M")
    return (t.hour * 60 + t.minute, parcel.priority, parcel.parcel_id)

def merge_sort_parcels(parcels):
    """Merge Sort: deadline ascending, priority ascending, then parcel ID."""
    if len(parcels) <= 1:
        return list(parcels)
    mid = len(parcels) // 2
    left = merge_sort_parcels(parcels[:mid])
    right = merge_sort_parcels(parcels[mid:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if _key(left[i]) <= _key(right[j]):
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]
