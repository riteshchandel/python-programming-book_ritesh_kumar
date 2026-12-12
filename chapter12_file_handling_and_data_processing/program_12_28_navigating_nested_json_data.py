import json

text = """{"programme": "B.Tech", "semesters": [
  {"no": 1, "courses": [{"code": "ICT-101", "credits": 4},
                        {"code": "BS-103", "credits": 3}]},
  {"no": 2, "courses": [{"code": "ICT-104", "credits": 4, "lab":
                         {"code": "ICT-154", "credits": 1}}]}]}"""
data = json.loads(text)

total = 0
for sem in data["semesters"]:
    credits = 0
    for c in sem["courses"]:
        credits += c["credits"]
        lab = c.get("lab")                    # optional nested object
        if lab:
            credits += lab["credits"]
    total += credits
    print(f"semester {sem['no']}: {credits} credits")
print("total:", total)
print(data["semesters"][1]["courses"][0]["lab"]["code"])
