from collections import defaultdict

sales = [("North", 1200), ("South", 950), ("North", 800),
         ("East", 1100), ("South", 700), ("North", 450)]

total_by_region = defaultdict(int)
for region, amount in sales:
    total_by_region[region] += amount
print(dict(total_by_region))

def new_stats():
    return {"count": 0, "total": 0, "max": float("-inf")}

stats = defaultdict(new_stats)            # a custom factory
for region, amount in sales:
    s = stats[region]
    s["count"] += 1
    s["total"] += amount
    s["max"] = max(s["max"], amount)
for region, s in stats.items():
    print(region, s)
