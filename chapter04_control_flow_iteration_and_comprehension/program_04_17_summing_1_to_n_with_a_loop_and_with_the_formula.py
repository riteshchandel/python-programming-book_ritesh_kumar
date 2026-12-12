n = 100
total = 0
for k in range(1, n + 1):      # stop is excluded, hence n + 1
    total += k

print("Sum by loop    :", total)
print("Sum by formula :", n * (n + 1) // 2)
