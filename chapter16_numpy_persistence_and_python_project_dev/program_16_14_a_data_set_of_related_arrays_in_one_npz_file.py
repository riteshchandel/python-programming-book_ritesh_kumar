import numpy as np

stations = np.array(["Anand Vihar", "ITO", "Lodhi Road"])
start = np.datetime64("2025-11-01T00", "h")
times = start + np.arange(48)                    # 48 hourly stamps
readings = np.random.default_rng(3).gamma(4, 35, (3, 48)).round(1)
np.savez("campaign.npz", stations=stations, times=times,
         readings=readings)

with np.load("campaign.npz") as bundle:          # allow_pickle=False
    print("arrays:", bundle.files)
    for key in bundle.files:
        a = bundle[key]
        print(f"  {key:9} shape {str(a.shape):8} dtype {a.dtype}")
    print("first and last time:", bundle["times"][[0, -1]])

notes = np.array([{"station": "ITO", "note": "sensor serviced"}],
                 dtype=object)
np.save("notes.npy", notes)                       # needs pickle
try:
    np.load("notes.npy")
except ValueError as e:
    print("ValueError:", e)
