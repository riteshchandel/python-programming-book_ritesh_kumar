def countdown(start):
    current = start
    while current >= 1:
        yield current
        current -= 1

print(list(countdown(3)))
print(list(countdown(3)))                 # a new generator each call
