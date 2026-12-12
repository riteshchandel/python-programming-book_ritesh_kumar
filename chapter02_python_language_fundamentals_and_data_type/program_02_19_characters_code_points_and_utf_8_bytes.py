for ch in ["A", "é", "अ", "₹", "🙂"]:
    data = ch.encode("utf-8")
    print(f"{ch}  U+{ord(ch):04X}  {len(data)} byte(s)  {data}")

text = "Aअ🙂"
print(len(text), "code points,",
      len(text.encode("utf-8")), "UTF-8 bytes")
