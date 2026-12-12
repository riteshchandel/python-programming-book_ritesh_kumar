readings = [21.4, 21.8, 22.1, 22.0]
time_steps = range(0, len(readings) * 15, 15)

for minute, reading in zip(time_steps, readings, strict=True):
    print(f"Minute {minute:2}: {reading} degree C")
