def controlled_process():
    processed = 0
    while True:
        try:
            item = yield f"ready ({processed} processed)"
            print("  processing", item)
            processed += 1
        except ValueError as error:
            print("  recovered from:", error)

gen = controlled_process()
print(next(gen))
print(gen.send("record-1"))
print(gen.throw(ValueError("corrupt record")))
print(gen.send("record-2"))
try:
    gen.throw(KeyError("missing field"))     # not handled
except KeyError as e:
    print("KeyError reached the caller:", e)
print(next(gen, "generator has finished"))
