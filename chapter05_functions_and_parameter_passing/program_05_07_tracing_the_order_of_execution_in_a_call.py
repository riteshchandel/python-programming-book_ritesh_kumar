def calculate():
    print("Step 1: Function started")
    value = 10 + 5
    print("Step 2: Calculation completed")
    return value
    print("This line is never reached")

print("Before function call")
result = calculate()
print("Returned value:", result)
print("After function call")
