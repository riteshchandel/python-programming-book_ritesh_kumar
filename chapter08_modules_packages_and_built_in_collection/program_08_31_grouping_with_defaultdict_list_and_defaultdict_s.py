from collections import defaultdict

enrolments = [("AI&DS", "Asha"), ("CSE", "Ravi"), ("AI&DS", "Meera"),
              ("CSE", "Kabir"), ("AI&DS", "Neha"), ("ECE", "Isha")]

by_branch = defaultdict(list)
for branch, student in enrolments:
    by_branch[branch].append(student)     # no "if branch in ..." check
for branch, names in by_branch.items():
    print(f"{branch:6} {names}")

skills = defaultdict(set)                 # unique values per key
for name, skill in [("Asha", "SQL"), ("Asha", "Python"),
                    ("Asha", "SQL"), ("Ravi", "Java")]:
    skills[name].add(skill)
print({k: sorted(v) for k, v in skills.items()})
