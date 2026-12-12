class A: pass
class B(A): pass

try:
    class C(A, B):              # A is listed before its own subclass
        pass
except TypeError as e:
    print("TypeError:", e)

class C(B, A):                  # consistent order
    pass
print([k.__name__ for k in C.__mro__])
