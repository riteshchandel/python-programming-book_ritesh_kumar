from contextlib import contextmanager, chdir
from pathlib import Path

@contextmanager
def opened_report(path, title):
    f = open(path, "w", encoding="utf-8")     # set-up
    f.write(f"# {title}\n")
    try:
        yield f                               # the with block runs
    finally:
        f.write("# end of report\n")         # clean-up, always
        f.close()

with opened_report("me.txt", "ME results") as rep:
    rep.write("104 Kabir Singh 58\n")
print(Path("me.txt").read_text(encoding="utf-8"), end="")

Path("archive").mkdir()
with chdir("archive"):                        # Python 3.11+
    Path("old.txt").write_text("archived\n", encoding="utf-8")
    print("inside :", Path.cwd().name)
print("outside:", Path.cwd().name, "|",
      [p.name for p in Path("archive").iterdir()])
