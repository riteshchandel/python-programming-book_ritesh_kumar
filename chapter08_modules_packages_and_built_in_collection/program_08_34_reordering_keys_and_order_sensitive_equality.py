from collections import OrderedDict

tasks = OrderedDict(compile="todo", test="todo", package="todo")
tasks.move_to_end("compile")              # to the right end
print(list(tasks))
tasks.move_to_end("package", last=False)  # to the left end
print(list(tasks))
print(tasks.popitem(last=False), tasks.popitem())
print(list(reversed(OrderedDict(a=1, b=2, c=3))))

left = OrderedDict([("a", 1), ("b", 2)])
right = OrderedDict([("b", 2), ("a", 1)])
print(left == right, dict(left) == dict(right))
print(left == {"b": 2, "a": 1})
