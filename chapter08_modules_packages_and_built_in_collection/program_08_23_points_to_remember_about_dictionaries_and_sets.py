profile = {"name": "Asha", "age": 20}
view = profile.keys()                  # a live view, not a copy
profile["age"] = 21                    # update keeps position
profile["city"] = "Delhi"              # new key goes to the end
print(view)
print(profile.get("course"), profile.get("course", "Not given"))
print("Asha" in profile, "name" in profile)    # 'in' tests keys

A, B = {1, 2, 3, 4}, {3, 4, 5, 6}
print(A | B, A & B, A - B, A ^ B)
print(type({}).__name__, type(set()).__name__)
print(sorted(set("banana")))
