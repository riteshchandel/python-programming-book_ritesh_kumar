import numpy as np

# PM2.5 (ug/m3) at 4 Delhi stations (rows) for 6 hours (columns)
pm = np.array([[ 92, 118, 135, 160, 210, 248],
               [ 75,  81,  97, 120, 166, 190],
               [140, 155, 182, 230, 281, 305],
               [ 60,  66,  70,  88, 104, 131]])
stations = np.array(["Anand Vihar", "ITO", "Punjabi Bagh", "Lodhi Rd"])

print("mean per station (axis=1):", pm.mean(axis=1))
print("max per hour     (axis=0):", pm.max(axis=0))
print("overall median           :", np.median(pm))
print("hour-to-hour change ITO  :", np.diff(pm[1]))
print("running total Lodhi Rd   :", np.cumsum(pm[3]))
print("sqrt of first row        :", np.sqrt(pm[0]).round(2))
print("add.reduce == sum        :",
      np.add.reduce(pm[0]) == pm[0].sum())
out = np.empty(pm.shape)
np.multiply(pm, 0.5, out=out)         # result written into out
pm_float = pm.astype(float)
pm_float /= 1000                       # in place: no new array
print("in-place, mg/m3          :", pm_float[0].round(3))
