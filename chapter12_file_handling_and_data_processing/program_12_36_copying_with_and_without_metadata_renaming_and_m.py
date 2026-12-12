import shutil, time, os
from pathlib import Path

Path("inbox").mkdir(); Path("backup").mkdir(); Path("done").mkdir()
src = Path("inbox/marks_nov.csv")
src.write_text("roll,marks\n101,88\n", encoding="utf-8")
os.utime(src, (time.time() - 86400 * 30,) * 2)   # 30 days old

c1 = shutil.copy("inbox/marks_nov.csv", "backup/copy.csv")
c2 = shutil.copy2("inbox/marks_nov.csv", "backup/copy2.csv")
age = lambda p: round((time.time() - Path(p).stat().st_mtime) / 86400)
for name, c in [("copy ", c1), ("copy2", c2)]:
    same = age(c) == age(src)
    print(f"{name} keeps timestamp? {same} ({age(c)} days)")

renamed = src.rename("inbox/marks_2026_11.csv")    # same folder
moved = shutil.move(str(renamed), "done")           # another folder
print("moved to:", moved, "| inbox:", list(Path("inbox").iterdir()))
shutil.copytree("done", "done_backup")
print("tree copy:", [p.name for p in Path("done_backup").iterdir()])
