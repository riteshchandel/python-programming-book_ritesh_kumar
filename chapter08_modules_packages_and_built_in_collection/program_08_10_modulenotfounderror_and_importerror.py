import textwrap

for statement in ("import mathematics",
                  "from math import sqroot",
                  "import json.parsers"):
    try:
        exec(statement)
    except ImportError as e:          # ModuleNotFoundError included
        print(f"{statement:25} -> {type(e).__name__}")
        print(textwrap.fill(str(e), 62, initial_indent="    ",
                            subsequent_indent="    "))
