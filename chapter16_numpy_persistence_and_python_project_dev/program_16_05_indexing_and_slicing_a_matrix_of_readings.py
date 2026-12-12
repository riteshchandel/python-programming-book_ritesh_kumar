import numpy as np

# PM2.5 (ug/m3) at 4 Delhi stations (rows) for 6 hours (columns)
pm = np.array([[ 92, 118, 135, 160, 210, 248],
               [ 75,  81,  97, 120, 166, 190],
               [140, 155, 182, 230, 281, 305],
               [ 60,  66,  70,  88, 104, 131]])
stations = np.array(["Anand Vihar", "ITO", "Punjabi Bagh", "Lodhi Rd"])

print("station 2, hour 4  :", pm[2, 4])          # row, column
print("last hour, all     :", pm[:, -1])
print("Lodhi Rd row       :", pm[3])
print("first 2 stations, hours 2-4:\n", pm[:2, 2:5])
print("every 2nd hour     :", pm[0, ::2])
print("reversed hours     :", pm[1, ::-1])
print("shape, strides     :", pm.shape, pm.strides,
      "| itemsize", pm.itemsize)
