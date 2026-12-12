"""Clean currency text taken from a bank statement or web page."""
raw_amounts = ["₹1,250.50", "₹ 99", "₹12,40,000.00", "N/A"]

for raw in raw_amounts:
    cleaned = raw.replace("₹", "").replace(",", "").strip()
    try:
        amount = float(cleaned)
        print(f"{raw:>14} -> {amount:12.2f}")
    except ValueError:
        print(f"{raw:>14} -> not a number")
