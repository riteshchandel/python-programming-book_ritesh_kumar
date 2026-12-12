import sys
import site
import os

print("executable :", sys.executable)
print("prefix     :", sys.prefix)
print("in a venv? :", sys.prefix != sys.base_prefix)
print("site-packages:")
for location in site.getsitepackages():
    print("   ", location)
print("path separator for PYTHONPATH:", repr(os.pathsep))
