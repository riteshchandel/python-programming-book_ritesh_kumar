import json

record = {"roll": 101, "name": "Asha", "cgpa": 9.1, "hosteller": True,
          "mentor": None, "subjects": ["Python", "Maths"],
          "scores": (88, 91), 7: "lucky"}
text = json.dumps(record)
print(text)
back = json.loads(text)
print(back == record)
print(back["scores"], type(back["scores"]).__name__)   # tuple -> list
print(list(back)[-1], type(list(back)[-1]).__name__)   # 7 -> "7"
