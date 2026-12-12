class Seat:
    def __init__(self, coach, number):
        self.coach, self.number = coach, number

    def __eq__(self, other):
        return isinstance(other, Seat) and \
            (self.coach, self.number) == (other.coach, other.number)

    def __hash__(self):                    # same fields as __eq__
        return hash((self.coach, self.number))

    def __repr__(self):
        return f"{self.coach}-{self.number}"

booked = {Seat("S4", 21): "Asha", Seat("S4", 22): "Ravi"}
print(booked[Seat("S4", 21)])              # a different, equal object
print(Seat("S4", 23) in booked)

key = Seat("B1", 5)
booked[key] = "Meera"
key.number = 6                             # mutating a key: a mistake
print(Seat("B1", 5) in booked, Seat("B1", 6) in booked, key in booked)
try:
    {["S4", 21]: "Asha"}
except TypeError as e:
    print("TypeError:", e)
