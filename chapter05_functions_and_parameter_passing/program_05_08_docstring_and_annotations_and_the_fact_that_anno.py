def compound_amount(principal: float, rate: float,
                    years: int) -> float:
    """Return the amount after annual compound interest.

    principal: initial deposit in rupees
    rate:      annual interest rate in per cent
    years:     number of complete years
    """
    return principal * (1 + rate / 100) ** years

print(compound_amount.__doc__.splitlines()[0])
for name, kind in compound_amount.__annotations__.items():
    print(f"  {name:9} -> {kind.__name__}")
print(round(compound_amount(100000, 7.1, 5), 2))

# Annotations are not enforced at run time
def area(length: float, width: float) -> float:
    return length * width

print(area("ab", 3))
