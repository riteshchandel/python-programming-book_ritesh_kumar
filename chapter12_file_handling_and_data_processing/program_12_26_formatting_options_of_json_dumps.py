import json

s = {"name": "अनन्या", "roll": 108, "marks": {"python": 95}}
print(json.dumps(s))                                   # default
print(json.dumps(s, ensure_ascii=False))               # readable Hindi
print(json.dumps(s, ensure_ascii=False, indent=2, sort_keys=True))
compact = json.dumps(s, ensure_ascii=False, separators=(",", ":"))
print(compact)
pretty = json.dumps(s, ensure_ascii=False, indent=2)
print(len(compact.encode()), "bytes compact,", len(pretty.encode()),
      "bytes indented")
