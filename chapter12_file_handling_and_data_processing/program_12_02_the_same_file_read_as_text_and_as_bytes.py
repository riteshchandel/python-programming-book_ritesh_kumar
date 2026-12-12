text = "Delhi दिल्ली ₹500"
with open("city.txt", "w", encoding="utf-8") as f:
    f.write(text)

with open("city.txt", encoding="utf-8") as f:     # text mode
    s = f.read()
with open("city.txt", "rb") as f:                 # binary mode
    b = f.read()

print(type(s).__name__, len(s), "characters")
print(type(b).__name__, len(b), "bytes")
print(b[:6], "...", b[6:9])
for ch in ["D", "द", "₹"]:
    print(ch, len(ch.encode("utf-8")), "byte(s) in UTF-8")
