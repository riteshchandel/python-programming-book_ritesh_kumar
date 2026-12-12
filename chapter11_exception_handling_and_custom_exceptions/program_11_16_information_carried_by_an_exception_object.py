import traceback

try:
    int("12a")
except ValueError as e:
    print("type   :", type(e).__name__)
    print("str    :", str(e))
    print("args   :", e.args)
    print("repr   :", repr(e))
    print("line no:", e.__traceback__.tb_lineno)
    print(traceback.format_exc().splitlines()[-1])
print("is e still defined?", "e" in dir())
