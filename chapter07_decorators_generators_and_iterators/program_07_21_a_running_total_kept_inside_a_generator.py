def running_total(values):
    total = 0
    for value in values:
        total += value
        yield total

daily_sales = [5200, 3100, 8700, 2400, 6600]
for day, total in enumerate(running_total(daily_sales), start=1):
    print(f"day {day}: cumulative sales Rs. {total}")
