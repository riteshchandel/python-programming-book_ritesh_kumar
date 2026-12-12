text = "Fee: ₹52,000 (रुपये)"
with open("fee.txt", "w", encoding="utf-8") as f:
    f.write(text)

try:
    with open("fee.txt", encoding="ascii") as f:
        f.read()
except UnicodeDecodeError as e:
    print("UnicodeDecodeError:", e.reason, "at byte", e.start)

with open("fee.txt", encoding="ascii", errors="replace") as f:
    print("replace :", f.read())
with open("fee.txt", encoding="cp1252", errors="replace") as f:
    print("cp1252  :", f.read())          # wrong guess: "mojibake"
with open("fee.txt", encoding="utf-8") as f:
    print("utf-8   :", f.read())
