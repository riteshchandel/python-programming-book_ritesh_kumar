def show(cls, depth=0, max_depth=2):
    if cls.__module__ != "builtins" or depth > max_depth:
        return
    print("    " * depth + cls.__name__)
    for sub in cls.__subclasses__():
        if sub.__name__ in WANTED or depth == 0:
            show(sub, depth + 1, max_depth)

WANTED = {"Exception", "SystemExit", "KeyboardInterrupt",
          "ArithmeticError", "ZeroDivisionError", "OverflowError",
          "LookupError", "IndexError", "KeyError", "OSError",
          "FileNotFoundError", "PermissionError", "ValueError",
          "TypeError", "NameError", "AttributeError", "ImportError",
          "RuntimeError", "BaseExceptionGroup"}
show(BaseException)
