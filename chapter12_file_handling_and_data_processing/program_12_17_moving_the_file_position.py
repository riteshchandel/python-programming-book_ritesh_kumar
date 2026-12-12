with open("alphabet.bin", "wb") as f:
    f.write(b"ABCDEFGHIJKLMNOPQRSTUVWXYZ")

with open("alphabet.bin", "rb") as f:
    print(f.read(5), f.tell())            # 5 bytes read, position 5
    f.seek(10)                            # absolute position
    print(f.read(3), f.tell())
    f.seek(-4, 2)                         # 4 bytes before the end
    print(f.read(), f.tell())
    f.seek(-6, 1)                         # 6 back from here
    print(f.read(2))

with open("city.txt", "w", encoding="utf-8") as f:
    f.write("दिल्ली Delhi")
with open("city.txt", encoding="utf-8") as f:
    f.read(3)                             # 3 characters ...
    print("text-mode tell():", f.tell())  # ... is 9 bytes
