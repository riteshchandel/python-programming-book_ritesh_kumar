def show(label, value):
    print("Evaluating", label)
    return value

answer = show("left", 8) + show("right", 5) * show("third", 2)
print("Answer:", answer)
