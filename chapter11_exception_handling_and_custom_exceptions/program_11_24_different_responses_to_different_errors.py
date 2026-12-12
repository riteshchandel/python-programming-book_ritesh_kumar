text = input("Enter amount and number of months: ")
try:
    amount, months = text.split()
    emi = float(amount) / int(months)
except ValueError as e:
    print("Input error:", e)
except ZeroDivisionError:
    print("Number of months cannot be zero.")
else:
    print(f"Monthly instalment: Rs. {emi:,.2f}")
