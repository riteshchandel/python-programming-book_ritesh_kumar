import sys

print("Python executable:", sys.executable)
print("Python version:", sys.version.split()[0])
print("Module search path:")
for location in sys.path:
    print(location)
