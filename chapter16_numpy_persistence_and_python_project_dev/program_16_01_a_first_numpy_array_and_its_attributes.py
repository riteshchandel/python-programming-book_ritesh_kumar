import numpy as np

print("NumPy version:", np.__version__)
marks_list = [72, 85, 64, 91]
marks = np.array(marks_list)
print("list * 2 :", marks_list * 2)        # repeats the sequence
print("array * 2:", marks * 2)             # doubles every element
print("array + 5:", marks + 5)
try:
    marks_list + 5
except TypeError as e:
    print("list + 5 : TypeError:", e)

pm25 = np.array([[ 88.0, 112.5, 140.2],     # 2 stations x 3 hours
                 [ 61.4,  75.0,  98.6]])
for name in ("ndim", "shape", "size", "dtype", "itemsize", "nbytes"):
    print(f"pm25.{name:8} = {getattr(pm25, name)}")
