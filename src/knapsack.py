def knapsack_select(parcels, capacity):
    """Exact 0/1 Knapsack DP; returns selected parcels and the complete DP table."""
    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, p in enumerate(parcels, 1):
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i-1][cap]
            if p.weight <= cap:
                dp[i][cap] = max(dp[i][cap], p.value + dp[i-1][cap-p.weight])
    chosen, cap = [], capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i-1][cap]:
            p = parcels[i-1]
            chosen.append(p)
            cap -= p.weight
    chosen.reverse()
    return {"selected": chosen, "total_weight": sum(p.weight for p in chosen),
            "total_value": sum(p.value for p in chosen), "max_value": dp[n][capacity],
            "dp_table": dp}
