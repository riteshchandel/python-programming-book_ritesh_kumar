import os
from pathlib import Path

layout = {"data/raw": ["a.csv", "b.csv"], "data/clean": ["a.csv"],
          "data/raw/old": ["x.csv", "y.csv", "z.txt"]}
for d, files in layout.items():
    Path(d).mkdir(parents=True, exist_ok=True)
    for name in files:
        (Path(d) / name).write_text("roll,marks\n" * 50,
                                    encoding="utf-8")

for folder, subfolders, files in os.walk("data"):
    size = sum(os.path.getsize(os.path.join(folder, f)) for f in files)
    print(f"{folder:14}{len(subfolders)} folders {len(files)} files"
          f" {size:>5} bytes")
