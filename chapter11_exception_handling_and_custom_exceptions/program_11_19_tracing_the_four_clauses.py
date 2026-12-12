def process(text):
    print(f"input {text!r}:")
    try:
        print("  try: converting")
        value = 100 / int(text)
    except ValueError:
        print("  except ValueError")
    else:
        print(f"  else: result {value}")
    finally:
        print("  finally: done")

for text in ["4", "four"]:
    process(text)
try:
    process("0")                         # no matching handler
except ZeroDivisionError:
    print("  (ZeroDivisionError reached the caller)")
