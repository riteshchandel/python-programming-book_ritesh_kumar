from collections import Counter

morning = Counter(tea=5, coffee=3, juice=2)
evening = Counter(tea=2, coffee=4, water=3)
print("sum       :", morning + evening)
print("difference:", morning - evening)    # only positive counts kept
print("min (&)   :", morning & evening)
print("max (|)   :", morning | evening)

counts = Counter(A=4, B=0, C=-2)
print(+counts, -counts)
