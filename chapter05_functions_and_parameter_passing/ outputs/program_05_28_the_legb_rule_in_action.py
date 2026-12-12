x = "global x"

def outer():
    x = "enclosing x"
    def inner():
        x = "local x"
        print("inner sees  :", x)
    inner()
    print("outer sees  :", x)

outer()
print("module sees :", x)

def outer2():
    y = "from enclosing scope"
    def inner2():
        print("inner2 finds:", y)       # E: not local, so look out
        print("built-in len:", len(y))  # B: found in builtins
    inner2()

outer2()
