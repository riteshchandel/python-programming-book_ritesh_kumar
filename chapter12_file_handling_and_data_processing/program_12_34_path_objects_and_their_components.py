from pathlib import Path, PureWindowsPath

p = Path("reports") / "2026" / "nov" / "cse_results.csv"
print(p)
print("name:", p.name, "| stem:", p.stem, "| suffix:", p.suffix)
print("parent:", p.parent, "| parts:", p.parts)
print("absolute?", p.is_absolute(), "| exists?", p.exists())
print("with .json:", p.with_suffix(".json"))
print("cwd folder name:", Path.cwd().name)
print("resolved ends with:", Path("notice.txt").resolve().parts[-2:])
w = PureWindowsPath(r"C:\Users\Asha\Documents\marks.xlsx")
print("Windows path:", w.drive, w.parent.name, w.suffix)
