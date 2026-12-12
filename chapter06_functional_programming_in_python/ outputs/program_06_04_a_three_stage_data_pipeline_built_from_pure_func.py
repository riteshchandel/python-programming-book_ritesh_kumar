def valid_readings(readings):
    return [r for r in readings if r is not None and -40 <= r <= 140]

def to_celsius(fahrenheit_values):
    return [round((f - 32) * 5 / 9, 1) for f in fahrenheit_values]

def average(values):
    return round(sum(values) / len(values), 2) if values else None

readings_f = [68, 72, None, 77, 980, 80, -5]    # 980: a sensor fault
cleaned = valid_readings(readings_f)
converted = to_celsius(cleaned)
print(cleaned)
print(converted)
print(average(converted))
print(readings_f)                       # the raw data is untouched
