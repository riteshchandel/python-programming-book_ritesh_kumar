class Engine:
    def __init__(self, fuel, power_kw):
        self.fuel, self.power_kw = fuel, power_kw
        self.running = False

    def start(self):
        self.running = True
        return f"{self.fuel} engine ({self.power_kw} kW) started"

class ElectricMotor:
    def __init__(self, battery_kwh):
        self.battery_kwh = battery_kwh
    def start(self):
        return f"motor ready, battery {self.battery_kwh} kWh"

class Car:                                  # a car HAS an engine
    def __init__(self, model, power_unit):
        self.model = model
        self.power_unit = power_unit        # composition

    def start(self):                        # delegation
        return f"{self.model}: " + self.power_unit.start()

print(Car("Swift", Engine("petrol", 66)).start())
print(Car("Nexon EV", ElectricMotor(40.5)).start())
