from itertools import count, cycle, islice, takewhile, chain

print(list(islice(count(10, 5), 6)))          # 10, 15, 20, ...

# Live example: a weekly duty roster that repeats forever
staff = cycle(["Asha", "Ravi", "Neha"])
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
print(" ".join(f"{d}:{p}" for d, p in zip(days, staff)))

# Powers of 2 that fit in one byte
print(list(takewhile(lambda x: x < 256, (2 ** k for k in count()))))

print(list(chain("AB", [1, 2], range(3))))    # one stream from three
