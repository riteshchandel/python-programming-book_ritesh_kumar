def receiver():
    print("  generator started")
    value = yield "Ready"
    print("  received:", value)
    yield f"Processed {value!r}"

gen = receiver()
print(next(gen))                  # run to the first yield
print(gen.send("Hello"))          # resume; yield evaluates to "Hello"
