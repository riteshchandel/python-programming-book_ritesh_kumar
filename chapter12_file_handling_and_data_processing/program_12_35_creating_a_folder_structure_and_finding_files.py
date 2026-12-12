from pathlib import Path

root = Path("project")
for sub in ["input", "output", "archive", "temp", "input/2026/nov"]:
    (root / sub).mkdir(parents=True, exist_ok=True)   # safe to repeat
for f in ["input/cse.csv", "input/ece.csv", "input/2026/nov/me.csv"]:
    (root / f).write_text("roll,marks\n", encoding="utf-8")
(root / "output" / "summary.json").write_text("{}", encoding="utf-8")

print("top level:", sorted(p.name for p in root.iterdir()))
inp = root / "input"
print("input/*.csv:", sorted(p.name for p in inp.glob("*.csv")))
print("all csv   :", sorted(str(p.relative_to(root))
                            for p in root.rglob("*.csv")))
try:
    (root / "input").mkdir()                       # already exists
except FileExistsError as e:
    print("FileExistsError:", e.filename)
