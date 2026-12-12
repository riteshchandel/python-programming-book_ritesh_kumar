responses = [
    {"status": "SUCCESS", "txn_id": "T8812", "amount": 450.0},
    {"status": "FAILED", "reason": "Insufficient balance"},
    {"status": "PENDING"},
    {"code": 500},
]

for response in responses:
    match response:
        case {"status": "SUCCESS", "txn_id": txn, "amount": amount}:
            print(f"Paid Rs. {amount:.2f}, reference {txn}")
        case {"status": "FAILED", "reason": reason}:
            print("Payment failed:", reason)
        case {"status": "PENDING", **rest}:
            print("Payment pending; extra fields:", rest)
        case _:
            print("Unrecognised response:", response)
