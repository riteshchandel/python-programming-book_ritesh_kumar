class O: pass
class A(O): pass
class B(O): pass
class C(O): pass
class D(A, B): pass
class E(B, C): pass
class F(D, E): pass

for cls in (D, E, F):
    names = " -> ".join(k.__name__ for k in cls.mro())
    print(f"{cls.__name__}: {names}")
