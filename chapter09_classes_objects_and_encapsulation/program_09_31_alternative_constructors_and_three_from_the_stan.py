from datetime import date

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    @classmethod
    def from_record(cls, line):              # "Asha,21,88"
        name, roll, marks = line.split(",")
        return cls(name.strip(), int(roll), float(marks))

    @classmethod
    def from_dict(cls, d):                   # e.g. from a JSON API
        return cls(d["name"], d["roll"], d["marks"])

    def __repr__(self):
        return f"Student({self.name!r}, {self.roll_no}, {self.marks})"

print(Student("Ravi", 22, 74.5))
print(Student.from_record("Asha, 21, 88"))
print(Student.from_dict({"name": "Meera", "roll": 23, "marks": 91}))

# alternative constructors already met in the standard library
print(date.fromisoformat("2026-08-01"))
print(dict.fromkeys(["math", "physics"], 0))
print(int.from_bytes(b"\x01\x00", "big"))
