actual = [10, 15, 20, 25]
predicted = [12, 14, 18, 27]

pairs = zip(actual, predicted, strict=True)
absolute_errors = [abs(a - p) for a, p in pairs]
mae = sum(absolute_errors) / len(absolute_errors)
print("Absolute errors    :", absolute_errors)
print("Mean absolute error:", mae)
