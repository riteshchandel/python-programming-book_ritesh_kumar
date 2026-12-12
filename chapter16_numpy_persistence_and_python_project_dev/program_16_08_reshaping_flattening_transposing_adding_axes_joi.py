import numpy as np

week = np.arange(1, 25)                 # 24 hourly readings
print(week.reshape(4, 6))               # 4 blocks of 6 hours
print("reshape(2, -1, 3) shape:", week.reshape(2, -1, 3).shape)
print("column-major order:\n", week.reshape(4, 6, order="F"))

m = week.reshape(4, 6)
print("ravel shares memory  :", np.shares_memory(m, m.ravel()))
print("flatten shares memory:", np.shares_memory(m, m.flatten()))
print("transpose shape:", m.T.shape,
      "| contiguous:", m.flags.c_contiguous, m.T.flags.c_contiguous)
row = np.array([1.0, 0.5, 2.0])
print("row[:, np.newaxis] shape:", row[:, np.newaxis].shape,
      "| np.expand_dims(row, 0):", np.expand_dims(row, 0).shape)

a, b = np.ones((2, 3)), np.zeros((2, 3))
print("concatenate axis 0:", np.concatenate([a, b]).shape,
      "| axis 1:", np.concatenate([a, b], axis=1).shape,
      "| stack:", np.stack([a, b]).shape)
print("split into 3:", [p.tolist() for p in np.split(week[:6], 3)])
try:
    week.reshape(5, 5)
except ValueError as e:
    print("ValueError:", e)
