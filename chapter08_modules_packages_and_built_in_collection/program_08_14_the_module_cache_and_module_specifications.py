import sys
import importlib.util

print("json loaded?", "json" in sys.modules)
import json
print("json loaded?", "json" in sys.modules)
print("same object :", sys.modules["json"] is json)

spec = importlib.util.find_spec("statistics")
print("statistics found at:", spec.origin)
print("no_such_module     :", importlib.util.find_spec("no_such"))
print("built-in sys       :", importlib.util.find_spec("sys").origin)
