values = [2, 4, 6]
original_id = id(values)
values[1] = 40
print(values, id(values) == original_id)

message = "data"
message = message + " science"
print(message)
print(type(message).__name__, "objects cannot be changed in place")
