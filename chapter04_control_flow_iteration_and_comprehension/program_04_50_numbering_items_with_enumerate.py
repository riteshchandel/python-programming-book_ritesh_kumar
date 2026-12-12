subjects = ["Python", "DBMS", "AI", "Computer Networks"]
for index, subject in enumerate(subjects):
    print(index, subject)

for number, subject in enumerate(subjects, start=1):
    print(f"{number}. {subject}")
