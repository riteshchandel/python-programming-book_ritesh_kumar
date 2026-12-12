def factorial(n, depth=0):
    pad = "    " * depth
    print(f"{pad}factorial({n}) called")
    if n <= 1:                                   # base case
        print(f"{pad}factorial({n}) returns 1")
        return 1
    result = n * factorial(n - 1, depth + 1)     # recursive case
    print(f"{pad}factorial({n}) returns {result}")
    return result

print("Answer:", factorial(4))
