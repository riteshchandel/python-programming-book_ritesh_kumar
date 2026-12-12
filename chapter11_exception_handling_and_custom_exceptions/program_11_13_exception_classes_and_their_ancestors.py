for cls in (FileNotFoundError, KeyError, ZeroDivisionError):
    print(f"{cls.__name__:18}", " -> ".join(
        c.__name__ for c in cls.__mro__[1:]))
print(issubclass(ModuleNotFoundError, ImportError),
      issubclass(UnboundLocalError, NameError),
      issubclass(IndentationError, SyntaxError))
