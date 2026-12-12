class Token:
    """Numbered tokens, as issued at a bank or hospital counter."""
    _next_number = 101               # class-level counter
    issued = 0

    def __init__(self, customer):
        self.customer = customer
        self.number = Token._next_number      # per-object value
        Token._next_number += 1
        Token.issued += 1

    def __str__(self):
        return f"Token {self.number}: {self.customer}"

for name in ["Asha", "Ravi", "Meera"]:
    print(Token(name))
print("Tokens issued today:", Token.issued)
