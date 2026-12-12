tests = ["lambda x: return x * 2",
         "lambda x: y = x * 2",
         "lambda x: (print(x), x * 2)[1]"]
for src in tests:
    try:
        f = eval(src)
        print("valid  :", src, "->", f(5))
    except SyntaxError as e:
        print("invalid:", src)
        print("        ", e.msg)
