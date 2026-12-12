def monthly_emi(principal, annual_rate, years, *, round_to=2):
    """Equated monthly instalment of a reducing-balance loan."""
    r = annual_rate / 12 / 100            # monthly rate
    n = years * 12                        # number of instalments
    if r == 0:
        return round(principal / n, round_to)
    growth = (1 + r) ** n
    return round(principal * r * growth / (growth - 1), round_to)

# Home loan of Rs. 30 lakh at 8.5% for 20 years
emi = monthly_emi(3000000, 8.5, 20)
print("EMI:", emi)
print("Total paid:", round(emi * 240))
print("Interest  :", round(emi * 240 - 3000000))

# Keyword arguments make a long call self-explaining
print(monthly_emi(principal=500000, annual_rate=10.5, years=5))
print(monthly_emi(120000, 0, 1))          # zero-interest offer
print(monthly_emi(500000, 10.5, 5, round_to=0))
