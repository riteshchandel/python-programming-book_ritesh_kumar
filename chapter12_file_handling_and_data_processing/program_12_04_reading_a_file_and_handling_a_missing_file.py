with open("notice.txt", "r", encoding="utf-8") as f:
    content = f.read()
print(content.splitlines()[1])
print(len(content), "characters read")

try:
    open("notise.txt", encoding="utf-8")       # a misspelt name
except FileNotFoundError as e:
    print("FileNotFoundError:", e.strerror, "->", e.filename)
