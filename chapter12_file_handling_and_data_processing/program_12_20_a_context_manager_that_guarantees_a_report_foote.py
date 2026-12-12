from datetime import datetime

class ReportFile:
    """Opens a report, writes a header and always writes a footer."""
    def __init__(self, path, title):
        self.path, self.title = path, title
        self.lines = 0

    def __enter__(self):
        self.f = open(self.path, "w", encoding="utf-8")
        self.f.write(f"== {self.title} ==\n")
        return self

    def add(self, text):
        self.f.write(text + "\n")
        self.lines += 1

    def __exit__(self, exc_type, exc, tb):
        status = "INCOMPLETE" if exc_type else "complete"
        self.f.write(f"== {self.lines} lines, {status} ==\n")
        self.f.close()
        return False

with ReportFile("cse.txt", "CSE toppers") as r:
    r.add("103 Meera Iyer 91")
    r.add("101 Asha Verma 88")

try:
    with ReportFile("ece.txt", "ECE toppers") as r:
        r.add("105 Nisha Gupta 82")
        raise ValueError("marks file for ECE is corrupt")
except ValueError:
    pass

for name in ("cse.txt", "ece.txt"):
    with open(name, encoding="utf-8") as f:
        print(f.read(), end="")
