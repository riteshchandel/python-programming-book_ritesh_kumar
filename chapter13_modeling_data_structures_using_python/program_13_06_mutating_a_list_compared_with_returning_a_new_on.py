def add_bonus(marks, bonus):
    for i in range(len(marks)):
        marks[i] += bonus                 # mutates the caller's list

def add_bonus_new(marks, bonus):
    marks = [m + bonus for m in marks]     # rebinds a local name only
    return marks

scores = [60, 72, 85]
add_bonus(scores, 5)
print("after add_bonus     :", scores)
result = add_bonus_new(scores, 5)
print("after add_bonus_new :", scores, "->", result)
