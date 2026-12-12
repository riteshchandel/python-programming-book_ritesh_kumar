python_class = {"Asha", "Ravi", "Neha", "Kabir", "Meera", "Isha"}
dbms_class = {"Ravi", "Meera", "Tanvi", "Arjun", "Isha"}

both = python_class & dbms_class
either = python_class | dbms_class
only_python = python_class - dbms_class

print("both  :", sorted(both))
print("only  Python:", sorted(only_python))
print("|A u B| =", len(either), " check:",
      len(python_class) + len(dbms_class) - len(both))
print("exactly one course:", sorted(python_class ^ dbms_class))
