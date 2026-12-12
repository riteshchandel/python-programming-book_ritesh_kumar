import numpy as np

# PM2.5 (ug/m3) at 4 Delhi stations (rows) for 6 hours (columns)
pm = np.array([[ 92, 118, 135, 160, 210, 248],
               [ 75,  81,  97, 120, 166, 190],
               [140, 155, 182, 230, 281, 305],
               [ 60,  66,  70,  88, 104, 131]])
stations = np.array(["Anand Vihar", "ITO", "Punjabi Bagh", "Lodhi Rd"])

print("hours 0, 3, 5 of ITO   :", pm[1, [0, 3, 5]])
print("worst hour per station :", pm.argmax(axis=1))
severe = pm > 250                       # Boolean mask, same shape
print("severe readings        :", pm[severe])
print("severe count / station :", severe.sum(axis=1))
print("stations ever severe   :", stations[severe.any(axis=1)])
moderate = (pm >= 61) & (pm <= 90)      # parentheses are required
print("moderate (61-90)       :", pm[moderate])
print("capped at 250          :\n", np.where(pm > 250, 250, pm))
try:
    pm[pm >= 61 and pm <= 90]
except ValueError as e:
    print("ValueError:", e)
