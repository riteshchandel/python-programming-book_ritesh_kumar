import json

with open("config.json", encoding="utf-8") as f:
    cfg = json.load(f)

print(cfg["app"], cfg["version"], "| pass mark", cfg["pass_mark"])
print("grade A+ from", cfg["grades"]["A+"], "| formats",
      cfg["export"]["formats"])

cfg["version"] = "1.5"                          # change a value
cfg["export"]["formats"].append("pdf")          # change nested data
cfg["maintenance"] = {"day": "Sunday", "hour": 2}   # add a section

with open("config.json", "w", encoding="utf-8") as f:
    json.dump(cfg, f, indent=2)
with open("config.json", encoding="utf-8") as f:
    print(json.load(f)["maintenance"])
