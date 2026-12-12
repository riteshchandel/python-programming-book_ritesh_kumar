f = open("notice.txt", encoding="utf-8")
try:
    print(f.readline().strip())
finally:
    f.close()                         # runs even if reading fails
print("closed:", f.closed)
try:
    f.readline()
except ValueError as e:
    print("ValueError:", e)
