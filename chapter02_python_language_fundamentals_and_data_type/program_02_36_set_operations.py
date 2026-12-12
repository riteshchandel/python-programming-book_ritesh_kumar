subjects = {"Python", "AI", "DBMS", "Python"}
print(len(subjects))                 # the duplicate is stored once
subjects.add("Networks")
print("AI" in subjects)

first = {1, 2, 3, 4}
second = {3, 4, 5, 6}
print(first | second)    # union
print(first & second)    # intersection
print(first - second)    # difference
print(first ^ second)    # symmetric difference
print(type({}), type(set()))
