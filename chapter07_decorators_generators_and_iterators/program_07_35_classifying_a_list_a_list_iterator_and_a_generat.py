from collections.abc import Iterable, Iterator, Generator

numbers = [10, 20, 30]
it = iter(numbers)
print(next(it), next(it), next(it), next(it, "exhausted"))

gen = (n for n in numbers)
for obj, name in ((numbers, "list"), (it, "list_iterator"),
                  (gen, "generator")):
    print(f"{name:14} iterable={isinstance(obj, Iterable)!s:5} "
          f"iterator={isinstance(obj, Iterator)!s:5} "
          f"generator={isinstance(obj, Generator)}")
