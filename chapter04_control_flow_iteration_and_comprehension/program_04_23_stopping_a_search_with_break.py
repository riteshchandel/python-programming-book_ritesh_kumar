student_ids = [104, 108, 112, 119, 125, 130]
target_id = 119

for student_id in student_ids:
    if student_id == target_id:
        print("Student found:", student_id)
        break
    print("Checked:", student_id)

print("Search operation completed.")
