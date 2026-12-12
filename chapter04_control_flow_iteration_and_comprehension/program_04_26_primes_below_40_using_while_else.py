"""Primes below 40 by trial division up to the square root."""
primes = []
for n in range(2, 40):
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            break                  # a factor exists: not prime
        divisor += 1
    else:
        primes.append(n)           # no break: n is prime
print(primes)
