from datetime import date

trials = [
    "10 / 0",
    "int('twelve')",
    "'Total: ' + 5",
    "[10, 20, 30][3]",
    "{'CSE': 120}['ECE']",
    "totl + 1",
    "'Delhi'.uppercase()",
    "date(2026, 2, 30)",
    "open('no_such_file.csv')",
    "import pandass",
]
for code in trials:
    try:
        eval(code) if not code.startswith("import") else exec(code)
    except Exception as e:
        print(f"{code:26} {type(e).__name__}: {e}")
