def amortisation(principal, annual_rate, years):
    """Yield (month, emi, interest, principal_paid, balance)."""
    r = annual_rate / 12 / 100
    n = years * 12
    growth = (1 + r) ** n
    emi = principal * r * growth / (growth - 1)
    balance = principal
    for month in range(1, n + 1):
        interest = balance * r
        repaid = emi - interest
        balance -= repaid
        yield month, emi, interest, repaid, max(balance, 0)

print(" month      EMI   interest  principal     balance")
schedule = amortisation(500000, 10.5, 5)       # 60 rows, made lazily
for month, emi, interest, repaid, balance in schedule:
    if month <= 3 or month >= 59:
        print(f"{month:6} {emi:8.2f} {interest:10.2f} "
              f"{repaid:10.2f} {balance:11.2f}")
    elif month == 4:
        print("   ...")
