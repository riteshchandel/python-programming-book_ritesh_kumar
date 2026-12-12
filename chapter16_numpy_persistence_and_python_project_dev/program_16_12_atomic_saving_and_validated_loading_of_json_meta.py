import json, os, tempfile
from pathlib import Path
import numpy as np

def save_json_atomic(path, data):
    """Write JSON to a temporary file, then rename it over path."""
    path = Path(path)
    fd, tmp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())          # data really on the disk
        os.replace(tmp, path)             # atomic on the same disk
    except BaseException:
        os.remove(tmp)
        raise

REQUIRED = {"schema_version": int, "campaign": str, "unit": str,
            "stations": list, "hours": int}

def load_metadata(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    for key, kind in REQUIRED.items():
        if key not in data:
            raise ValueError(f"missing field {key!r}")
        if not isinstance(data[key], kind):
            raise TypeError(f"{key!r} should be {kind.__name__}")
    if data["schema_version"] != 2:
        raise ValueError(f"unknown schema {data['schema_version']}")
    return data

hours = np.int64(168)                           # a NumPy integer
meta = {"schema_version": 2, "campaign": "Winter 2025, Delhi",
        "unit": "µg/m³", "stations": ["Anand Vihar", "ITO"],
        "hours": hours}
try:
    json.dumps(meta)
except TypeError as e:
    print("TypeError:", e)
meta["hours"] = int(hours)                     # or hours.item()
save_json_atomic("campaign.json", meta)
print(Path("campaign.json").read_text(encoding="utf-8"))
print("loaded:", load_metadata("campaign.json")["campaign"])
Path("old.json").write_text('{"campaign": "2019", "unit": "ppm"}')
try:
    load_metadata("old.json")
except (ValueError, TypeError) as e:
    print(type(e).__name__ + ":", e)
