class Passenger:
    def __new__(cls, *args):
        print("1. __new__ creates an empty", cls.__name__)
        return super().__new__(cls)

    def __init__(self, name, seat):
        print("2. __init__ fills in its attributes")
        self.name = name
        self.seat = seat

p = Passenger("Ananya", "14C")
print("3. the call returns:", p.name, p.seat)
