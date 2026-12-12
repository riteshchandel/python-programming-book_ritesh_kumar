import os
os.mkdir("reports")

attempts = [
    ("reports", "r", "utf-8"),                # a folder
    ("missing/2026/marks.txt", "w", "utf-8"), # no such folder
    ("notice.txt", "rw", "utf-8"),                # invalid mode
    ("notice.txt", "r", "utf-9"),                 # unknown encoding
]
for path, mode, enc in attempts:
    try:
        open(path, mode, encoding=enc)
    except (OSError, ValueError, LookupError) as e:
        print(f"{path:24}{mode:3}{type(e).__name__}: {e}")
