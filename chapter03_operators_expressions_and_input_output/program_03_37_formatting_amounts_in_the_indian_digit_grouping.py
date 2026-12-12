"""Show rupee amounts in the Indian lakh-crore digit grouping."""

def rupees(amount):
    """Return amount as text such as 'Rs. 12,34,567.89'."""
    whole, paise = f"{amount:.2f}".split(".")
    last3, rest = whole[-3:], whole[:-3]
    groups = []
    while rest:
        groups.insert(0, rest[-2:])    # two digits at a time
        rest = rest[:-2]
    return "Rs. " + ",".join(groups + [last3]) + "." + paise

for value in [950, 45_000, 1_234_567.891, 25_00_00_000]:
    print(f"{value:>16,.2f}   {rupees(value)}")
