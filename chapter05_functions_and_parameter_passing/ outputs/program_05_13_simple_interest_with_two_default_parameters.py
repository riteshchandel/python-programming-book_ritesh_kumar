def simple_interest(principal, rate=5.0, years=1):
    return principal * rate * years / 100

print(simple_interest(10000))
print(simple_interest(10000, 6.5))
print(simple_interest(10000, years=3))
print(simple_interest(10000, rate=7, years=2))
