import json, os, timeit
import numpy as np

rng = np.random.default_rng(7)
# one year of hourly PM2.5 at 10 stations, recorded to 0.1 ug/m3
data = rng.gamma(4.0, 30.0, size=(10, 365 * 24)).round(1)

np.savetxt("pm.csv", data, fmt="%.1f", delimiter=",")
with open("pm.json", "w") as f:
    json.dump(data.tolist(), f)
np.save("pm.npy", data)
np.savez_compressed("pm.npz", readings=data)

loaders = {"pm.csv": lambda: np.loadtxt("pm.csv", delimiter=","),
           "pm.json": lambda: np.array(json.load(open("pm.json"))),
           "pm.npy": lambda: np.load("pm.npy"),
           "pm.npz": lambda: np.load("pm.npz")["readings"]}
print(f"{data.size:,} values, {data.nbytes / 1e6:.2f} MB in memory")
print(f"{'file':9}{'size MB':>9}{'load ms':>10}  identical")
for name, load in loaders.items():
    ms = min(timeit.repeat(load, number=1, repeat=3)) * 1000
    same = np.array_equal(load(), data)
    print(f"{name:9}{os.path.getsize(name) / 1e6:>9.2f}{ms:>10.1f}"
          f"  {same}")
