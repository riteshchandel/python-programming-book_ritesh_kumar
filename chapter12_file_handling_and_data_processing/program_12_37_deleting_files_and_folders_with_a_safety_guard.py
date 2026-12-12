import shutil
from pathlib import Path

Path("old/logs").mkdir(parents=True)
Path("old/logs/a.log").write_text("x", encoding="utf-8")
Path("scratch.txt").write_text("x", encoding="utf-8")

Path("scratch.txt").unlink()                     # delete a file
Path("scratch.txt").unlink(missing_ok=True)      # no error if absent
try:
    Path("old").rmdir()                          # only empty folders
except OSError as e:
    print(type(e).__name__ + ":", e.strerror)

def remove_tree(path, allowed_root):
    path, root = Path(path).resolve(), Path(allowed_root).resolve()
    if path == root or not path.is_relative_to(root):
        raise PermissionError(f"refusing to delete {str(path)!r}")
    shutil.rmtree(path)

remove_tree("old", ".")                          # inside: allowed
print("old exists?", Path("old").exists())
for target in [".", "/"]:
    try:
        remove_tree(target, ".")
    except PermissionError as e:
        print("PermissionError:", e)
