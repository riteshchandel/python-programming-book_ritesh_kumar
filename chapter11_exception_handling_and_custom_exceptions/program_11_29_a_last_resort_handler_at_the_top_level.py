import traceback

def compute_sgpa(grades):
    points = {"O": 10, "A+": 9, "A": 8, "B+": 7, "B": 6}
    return sum(points[g] for g in grades) / len(grades)

def main():
    print("SGPA:", compute_sgpa(["O", "A+", "A"]))
    print("SGPA:", compute_sgpa(["O", "A++"]))     # a data error

try:
    main()
except Exception:                         # last line of defence
    print("Unexpected error; details written to the log:")
    print(traceback.format_exc().strip().splitlines()[-1])
    raise SystemExit(1)
