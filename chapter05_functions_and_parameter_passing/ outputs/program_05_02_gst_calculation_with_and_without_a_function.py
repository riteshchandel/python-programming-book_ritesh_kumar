# Without a function: the same GST formula is typed three times
bill_1 = 1200 + 1200 * 18 / 100
bill_2 = 850 + 850 * 18 / 100
bill_3 = 4999 + 4999 * 18 / 100
print(bill_1, bill_2, bill_3)

# With a function: the formula is written once and reused
def amount_with_gst(price, rate=18):
    """Return the price including GST at the given rate (%)."""
    return price + price * rate / 100

for price in (1200, 850, 4999):
    payable = amount_with_gst(price)
    print(f"Price {price:>5} -> payable Rs. {payable:.2f}")

# A rate change now needs one argument, not three edits
print("At 5% GST:", amount_with_gst(1200, 5))
