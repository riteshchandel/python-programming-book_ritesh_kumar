samples = {
    "unexpected indent": "x = 1\n    y = 2",
    "missing indent":    "def f():\nreturn 1",
    "mixed tabs":        "if True:\n\tx = 1\n        y = 2",
}
for label, source in samples.items():
    try:
        compile(source, "<sample>", "exec")
    except SyntaxError as e:          # IndentationError is a subclass
        print(f"{label:18}{type(e).__name__}: {e.msg}")
