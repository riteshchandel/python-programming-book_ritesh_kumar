import numpy as np

# PM2.5 (ug/m3) at 4 Delhi stations (rows) for 6 hours (columns)
pm = np.array([[ 92, 118, 135, 160, 210, 248],
               [ 75,  81,  97, 120, 166, 190],
               [140, 155, 182, 230, 281, 305],
               [ 60,  66,  70,  88, 104, 131]])
stations = np.array(["Anand Vihar", "ITO", "Punjabi Bagh", "Lodhi Rd"])

evening = pm[:, 4:]                  # basic slice: a VIEW
evening[0, 0] = 999
print("after editing the view, pm[0, 4] =", pm[0, 4])
print("shares memory:", np.shares_memory(pm, evening),
      "| evening.base is pm:", evening.base is pm)

picked = pm[[0, 2], 4:]              # integer-array index: a COPY
picked[0, 0] = -1
print("after editing the copy, pm[0, 4] =", pm[0, 4],
      "| shares:", np.shares_memory(pm, picked))

safe = pm[:, 4:].copy()              # explicit independent copy
safe[:] = 0
print("after zeroing the copy, pm[:, 4] =", pm[:, 4])
