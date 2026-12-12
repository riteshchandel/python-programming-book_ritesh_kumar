# A folder is a tree: name -> sub-folders/files, file -> size in KB
drive = {"Documents": {"Resume.pdf": 120, "Python": {"lab1.py": 4,
                                                      "lab2.py": 6}},
         "Photos": {"Goa": {"beach.jpg": 2400, "fort.jpg": 1800},
                    "id.png": 300},
         "notes.txt": 2}

def size(item):
    if isinstance(item, int):                   # a file: a leaf
        return item
    return sum(size(child) for child in item.values())

def show(tree, indent=0):
    for name, item in tree.items():
        kind = f"{item} KB" if isinstance(item, int) else \
            f"folder, {size(item)} KB"
        print("    " * indent + f"{name} ({kind})")
        if isinstance(item, dict):
            show(item, indent + 1)

show(drive)
print("total:", size(drive), "KB")
