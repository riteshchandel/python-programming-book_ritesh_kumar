students = {"21": {"name": "Asha", "marks": 88}}

def show(roll):
    try:                                     # far too much inside
        s = students[roll]
        print(s["name"], s["mark"])          # typo: should be "marks"
    except KeyError:
        print(f"no student with roll number {roll}")

def show_fixed(roll):
    try:
        s = students[roll]                   # only the risky lookup
    except KeyError:
        print(f"no student with roll number {roll}")
        return
    print(s["name"], s["mark"])              # the bug now shows itself

show("21")                                   # misleading message
try:
    show_fixed("21")
except KeyError as e:
    print("KeyError:", e, "<- the real problem")
