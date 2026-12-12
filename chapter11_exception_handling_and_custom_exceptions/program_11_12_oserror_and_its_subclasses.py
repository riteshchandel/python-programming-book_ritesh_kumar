import errno

e = OSError(errno.ENOENT, "No such file", "marks.csv")
print(type(e).__name__)                  # OSError picks the subclass
print(e.errno, e.strerror, e.filename)

for code in (errno.EACCES, errno.EEXIST, errno.ETIMEDOUT):
    print(code, type(OSError(code, "x")).__name__)

try:
    open("/no/such/folder/marks.csv")
except FileNotFoundError as e:
    print(isinstance(e, OSError), e.filename)
