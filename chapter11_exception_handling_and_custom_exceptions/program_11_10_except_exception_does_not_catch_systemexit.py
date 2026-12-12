import sys

def risky(kind):
    if kind == "exit":
        sys.exit(3)                      # raises SystemExit
    raise ValueError("bad data")

for kind in ["value", "exit"]:
    try:
        try:
            risky(kind)
        except Exception as e:           # ordinary handler
            print(f"{kind}: handled {type(e).__name__}")
    except BaseException as e:           # only to show what escaped
        name = type(e).__name__
        print(f"{kind}: {name} passed through, code {e.code}")
print(issubclass(SystemExit, Exception),
      issubclass(KeyboardInterrupt, Exception))
