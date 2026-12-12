import numpy as np

a = np.arange(6).reshape(6, 1)       # column (6, 1)
b = np.arange(4).reshape(1, 4)       # row    (1, 4)
print("(6,1) + (1,4) ->", (a + b).shape)

raw = np.array([[52.0, 61.0, 48.0],  # 4 hours x 3 sensors
                [55.0, 66.0, 50.0],
                [70.0, 80.0, 63.0],
                [64.0, 72.0, 59.0]])
scale = np.array([1.02, 0.97, 1.05])  # per-sensor calibration
offset = np.array([-1.5, 2.0, 0.0])
calibrated = raw * scale + offset    # (4,3) with (3,): row-wise
print("calibrated:\n", calibrated.round(2))
z = (raw - raw.mean(axis=0)) / raw.std(axis=0)    # column z-scores
print("z-score column means:", z.mean(axis=0).round(12))
print("row (hour) means as column:",
      raw.mean(axis=1, keepdims=True).shape)
centred = raw - raw.mean(axis=1, keepdims=True)    # (4,3)-(4,1)
print("each hour centred, row sums:", centred.sum(axis=1).round(12))
try:
    raw - raw.mean(axis=1)                         # (4,3) - (4,)
except ValueError as e:
    print("ValueError:", e)
