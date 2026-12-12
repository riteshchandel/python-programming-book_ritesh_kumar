record = ("Asha", [78, 85])
record[1].append(91)            # the list inside the tuple can change
print(record)

valid_keys = {"student_id": 101, 202: "number key",
              (1, 2): "tuple key"}
print(valid_keys)
print(hash("Python") == hash("Python"))
