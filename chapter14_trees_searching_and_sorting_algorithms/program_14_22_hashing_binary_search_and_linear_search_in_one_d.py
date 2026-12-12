import bisect

names = sorted(["Asha", "Ravi", "Meera", "Kabir", "Nisha", "Dev"])
phone = {"Asha": "98100 12345", "Ravi": "98100 23456",
         "Meera": "98100 34567", "Kabir": "98100 45678",
         "Nisha": "98100 56789", "Dev": "98100 67890"}

print("exact lookup   :", phone["Meera"])                # hashing
i = bisect.bisect_left(names, "M")                     # ordered data
j = bisect.bisect_left(names, "O")
print("names M to N   :", names[i:j])                   # range query
print("contains 'era' :", [n for n in names if "era" in n])  # linear
print("nearest after 'Dhruv':", names[bisect.bisect(names, "Dhruv")])
