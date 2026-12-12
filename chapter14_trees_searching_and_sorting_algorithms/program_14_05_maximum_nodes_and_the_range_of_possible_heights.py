import math

print(f"{'height h':>9}{'max nodes':>11}{'max leaves':>12}")
for h in range(0, 6):
    print(f"{h:>9}{2 ** (h + 1) - 1:>11}{2 ** h:>12}")

print(f"{'nodes n':>9}{'min height':>12}{'max height':>12}")
for n in [1, 7, 100, 1000, 10**6]:
    print(f"{n:>9}{math.ceil(math.log2(n + 1)) - 1:>12}{n - 1:>12}")
