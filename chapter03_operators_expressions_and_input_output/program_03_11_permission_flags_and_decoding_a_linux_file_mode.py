READ, WRITE, EXECUTE = 4, 2, 1          # one bit for each right

permissions = READ | WRITE              # 110
permissions |= EXECUTE                  # switch on execute: 111
permissions &= ~WRITE                   # switch off write:  101
print(f"{permissions:03b}")
print("read:", bool(permissions & READ),
      "write:", bool(permissions & WRITE),
      "execute:", bool(permissions & EXECUTE))

# The same idea in Linux file modes, e.g. chmod 754 report.sh
mode = 0o754
for who, shift in [("owner", 6), ("group", 3), ("others", 0)]:
    bits = (mode >> shift) & 0b111
    pairs = [("r", READ), ("w", WRITE), ("x", EXECUTE)]
    text = "".join(ch if bits & flag else "-" for ch, flag in pairs)
    print(f"{who:7}{bits}  {text}")
