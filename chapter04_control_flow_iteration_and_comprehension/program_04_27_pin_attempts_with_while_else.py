"""ATM-style PIN check: three attempts, then the card is blocked."""
CORRECT_PIN = "4826"
attempts = 0

while attempts < 3:
    attempts += 1
    pin = input(f"Attempt {attempts}: enter PIN: ")
    if pin == CORRECT_PIN:
        print("PIN accepted. Welcome!")
        break
    print("Incorrect PIN.")
else:
    print("Three wrong attempts. Card blocked; contact your bank.")
