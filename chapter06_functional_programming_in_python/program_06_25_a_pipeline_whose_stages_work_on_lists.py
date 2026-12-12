def pipe(value, *functions):
    for function in functions:
        value = function(value)
    return value

def remove_missing(values):
    return [v for v in values if v is not None]

def keep_non_negative(values):
    return [v for v in values if v >= 0]

def to_millimetres(values):
    return [round(v * 1000, 1) for v in values]

measurements = [0.12, None, 0.08, -0.02, 0.15]
print(pipe(measurements, remove_missing, keep_non_negative,
           to_millimetres))
