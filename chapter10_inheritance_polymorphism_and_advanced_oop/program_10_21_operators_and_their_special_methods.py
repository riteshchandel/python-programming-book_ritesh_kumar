a, b = 7, 5
print(a + b, a.__add__(b))           # + calls __add__
print(a < b, a.__lt__(b))
print(len("Delhi"), "Delhi".__len__())
print(1.5 + 2, (1.5).__add__(2), (2).__add__(1.5))   # int gives up
print((1.5).__radd__(2))             # float helps out
