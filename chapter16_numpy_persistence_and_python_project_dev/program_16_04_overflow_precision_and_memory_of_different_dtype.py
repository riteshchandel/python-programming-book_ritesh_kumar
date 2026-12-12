import numpy as np

pixels = np.array([250, 100, 5], dtype=np.uint8)
print("uint8 pixels + 10:", pixels + 10)          # wraps round at 256
print("safe            :", pixels.astype(np.int16) + 10)
print("int8 range      :", np.iinfo(np.int8).min, "to",
      np.iinfo(np.int8).max)
x = np.float32(0.1)
print("float32 0.1     :", f"{x:.12f}", "| float64:",
      f"{np.float64(0.1):.12f}")
print("float32 eps     :", np.finfo(np.float32).eps,
      "| float64 eps:", np.finfo(np.float64).eps)
for t in (np.int8, np.int32, np.int64, np.float32, np.float64,
          np.complex128, np.bool_):
    a = np.zeros(1_000_000, dtype=t)
    print(f"{np.dtype(t).name:11} {a.itemsize:2} bytes/item"
          f" -> {a.nbytes / 1e6:5.1f} MB per million")
