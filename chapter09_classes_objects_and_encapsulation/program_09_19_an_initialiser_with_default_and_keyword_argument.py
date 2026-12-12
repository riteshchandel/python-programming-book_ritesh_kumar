class Ticket:
    def __init__(self, passenger, train, travel_class="SL",
                 berth=None, concession=False):
        self.passenger = passenger
        self.train = train
        self.travel_class = travel_class
        self.berth = berth
        self.concession = concession

    def __repr__(self):
        return (f"Ticket({self.passenger}, {self.train}, "
                f"{self.travel_class}, berth={self.berth}, "
                f"concession={self.concession})")

print(Ticket("Ravi", 12951))
print(Ticket("Asha", 12002, "3A", berth="LB"))
print(Ticket("Meera", 22436, concession=True))
