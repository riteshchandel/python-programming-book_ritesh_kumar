def add_bonus(marks):            # mutates the object it receives
    marks.append(5)
    print("  inside add_bonus :", marks, id(marks) == ID)

def replace_list(marks):         # rebinds its own local name only
    marks = [100, 100]
    print("  inside replace   :", marks, id(marks) == ID)

def increment(n):                # integers are immutable
    n = n + 1
    return n

scores = [70, 80]
ID = id(scores)
add_bonus(scores)
print("after add_bonus    :", scores)
replace_list(scores)
print("after replace_list :", scores)

count = 10
new_count = increment(count)
print("count =", count, " new_count =", new_count)
