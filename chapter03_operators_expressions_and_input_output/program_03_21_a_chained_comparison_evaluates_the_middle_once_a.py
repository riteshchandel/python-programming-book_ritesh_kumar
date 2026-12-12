def reading():
    print("sensor read")
    return 27

print(18 <= reading() <= 35)     # the middle is evaluated once
print(5 < 2 < (1 / 0))           # stops at the first False
