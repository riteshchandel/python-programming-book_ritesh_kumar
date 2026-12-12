student_name = input("Enter student name: ")
marks1 = float(input("Enter marks in subject 1: "))
marks2 = float(input("Enter marks in subject 2: "))
marks3 = float(input("Enter marks in subject 3: "))

average = (marks1 + marks2 + marks3) / 3
all_valid = (0 <= marks1 <= 100 and
             0 <= marks2 <= 100 and
             0 <= marks3 <= 100)
eligible = all_valid and average >= 40

print("Student:", student_name)
print("Average:", round(average, 2))
print("Eligible:", eligible)
