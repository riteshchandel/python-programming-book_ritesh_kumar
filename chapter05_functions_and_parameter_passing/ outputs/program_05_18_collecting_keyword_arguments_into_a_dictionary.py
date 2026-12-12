def show_details(**kwargs):
    print(kwargs, type(kwargs).__name__)

show_details(name="Asha", age=20, department="AI&DS")
show_details()

# Live example: the optional fields of a UPI payment record
def payment_record(payer, payee, amount, **extra):
    print(f"{payer} -> {payee}: Rs. {amount}")
    for key, value in extra.items():
        print(f"   {key:<8}: {value}")

payment_record("Asha", "CampusCafe", 120, note="Lunch",
               mode="UPI", ref="TXN4821")
payment_record("Ravi", "Bookshop", 450)
