name = "Asha"
marks = 87.456
amount = 125678.5
ratio = 0.875

print(f"Student: {name}")
print(f"Marks: {marks:.2f}")
print(f"Amount: {amount:,.2f}")
print(f"Ratio: {ratio:.1%}")
print(f"|{'Python':^12}|")
print(f"|{amount:>12,.2f}|")

student, score = "Kabir", 92
print("Student: {}, Score: {}".format(student, score))
print("Student: %s, Score: %d" % (student, score))
