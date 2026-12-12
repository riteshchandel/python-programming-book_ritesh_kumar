import numpy as np

print(np.array([2, 4.5, 7]), np.array([2, 4.5, 7]).dtype)  # upcast
print(np.zeros((2, 3), dtype=np.int32))
print(np.full((2, 2), 7.5))
print(np.eye(3, dtype=int))
print(np.diag([4, 7, 9]).diagonal())
print("arange :", np.arange(0, 10, 2))
print("linspace:", np.linspace(0, 1, 5))
r = np.arange(1, 1.3, 0.1)                     # stop excluded?
print("arange(1, 1.3, 0.1):", r, "| last:", float(r[-1]))
print("linspace(1, 1.2, 3):", np.linspace(1, 1.2, 3))
template = np.array([[3, 1], [4, 1]])
print("zeros_like:", np.zeros_like(template).tolist(),
      "| full_like:", np.full_like(template, 9).tolist())
try:
    np.array([[1, 2, 3], [4, 5]])                # ragged rows
except ValueError as e:
    print("ValueError:", str(e).split(".")[0])
