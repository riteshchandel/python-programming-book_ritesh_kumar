import sys
import numpy as np

n = 1_000_000
readings = [float(i) for i in range(n)]
arr = np.array(readings)

list_bytes = sys.getsizeof(readings) + sum(sys.getsizeof(x)
                                           for x in readings)
print(f"list of {n:,} floats : {list_bytes / 2**20:6.1f} MB")
print(f"float64 ndarray     : {arr.nbytes / 2**20:6.1f} MB")
print(f"float32 ndarray     : "
      f"{arr.astype(np.float32).nbytes / 2**20:6.1f} MB")
print("type of one list item :", type(readings[0]).__name__)
print("type of one array item:", type(arr[0]).__name__)
