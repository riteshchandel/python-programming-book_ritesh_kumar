import json

REQUIRED = {"roll": int, "name": str, "marks": (int, float)}

def validate(rec, i):
    problems = []
    if not isinstance(rec, dict):
        return [f"record {i}: not an object"]
    for field, kind in REQUIRED.items():
        if field not in rec:
            problems.append(f"record {i}: '{field}' missing")
        elif not isinstance(rec[field], kind) or \
                isinstance(rec[field], bool):
            problems.append(f"record {i}: '{field}' has wrong type "
                            f"({type(rec[field]).__name__})")
    return problems

bad_text = '{"roll": 101,\n "name": "Asha",\n "marks": 88,,}'
try:
    json.loads(bad_text)
except json.JSONDecodeError as e:
    print(f"JSONDecodeError: {e.msg}")
    print(f"  at line {e.lineno}, column {e.colno}")

good_syntax = """[{"roll": 101, "name": "Asha", "marks": 88},
 {"roll": "102", "name": "Ravi", "marks": "eighty"},
 {"name": "Meera"}, "not a record"]"""
data = json.loads(good_syntax)                   # parses without error
for i, rec in enumerate(data, start=1):
    for p in validate(rec, i):
        print(p)
