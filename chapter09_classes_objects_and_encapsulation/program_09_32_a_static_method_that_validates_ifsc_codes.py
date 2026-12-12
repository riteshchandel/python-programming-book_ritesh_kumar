class BankBranch:
    def __init__(self, name, ifsc):
        if not BankBranch.is_valid_ifsc(ifsc):
            raise ValueError(f"invalid IFSC code: {ifsc}")
        self.name = name
        self.ifsc = ifsc

    @staticmethod
    def is_valid_ifsc(code):
        """4 letters, the digit 0, then 6 letters or digits."""
        return (len(code) == 11 and code[:4].isalpha()
                and code[:4].isupper() and code[4] == "0"
                and code[5:].isalnum())

for code in ["SBIN0001234", "HDFC0ABC123", "SBIN1001234", "sbi0001"]:
    print(f"{code:12}", BankBranch.is_valid_ifsc(code))

branch = BankBranch("Rohini Sector 3", "SBIN0001234")
print(branch.is_valid_ifsc("PUNB0123400"))   # via an instance too
