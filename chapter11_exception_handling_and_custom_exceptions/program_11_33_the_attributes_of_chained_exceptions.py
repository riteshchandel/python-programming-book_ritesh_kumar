import json

def load_settings(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        raise RuntimeError("settings file is corrupt") from e

def implicit():
    try:
        {}["missing"]
    except KeyError:
        1 / 0                           # new error in the handler

def hidden(text):
    try:
        return int(text)
    except ValueError:
        raise TypeError("expected digits") from None

for f, arg in [(load_settings, "{bad json"), (implicit, None),
               (hidden, "x")]:
    try:
        f(arg) if arg is not None else f()
    except Exception as e:
        print(f"{f.__name__}: raised {type(e).__name__}")
        print(f"    __cause__   = {type(e.__cause__).__name__}")
        print(f"    __context__ = {type(e.__context__).__name__}")
        print(f"    __suppress_context__ = {e.__suppress_context__}")
