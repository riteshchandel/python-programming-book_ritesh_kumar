from dataclasses import dataclass

@dataclass
class Student:
    roll: int
    name: str
    branch: str
    cgpa: float

students = [Student(101, "Asha", "CSE", 9.1),
            Student(102, "Ravi", "ECE", 7.4),
            Student(103, "Meera", "CSE", 8.6),
            Student(104, "Kabir", "ME", 6.9)]

first = next((s for s in students if s.branch == "ECE"), None)
print("first ECE student :", first.name if first else None)
print("anyone below 7.0? :", any(s.cgpa < 7.0 for s in students))
print("all CSE above 8.5?:", all(s.cgpa > 8.5 for s in students
                                  if s.branch == "CSE"))
print("all matching CSE  :",
      [s.name for s in students if s.branch == "CSE"])
print("no such branch    :", next((s for s in students
                                   if s.branch == "Civil"), None))
