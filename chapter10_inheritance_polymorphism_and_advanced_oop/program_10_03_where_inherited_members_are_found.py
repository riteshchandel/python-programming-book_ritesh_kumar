class Device:
    category = "electronics"

    def __init__(self, brand):
        self.brand = brand

    def power_on(self):
        return f"{self.brand} device is on"

class Laptop(Device):
    def __init__(self, brand, ram_gb):
        super().__init__(brand)
        self.ram_gb = ram_gb

    def specs(self):                       # new behaviour
        return f"{self.brand} laptop, {self.ram_gb} GB RAM"

lap = Laptop("Lenovo", 16)
print(lap.power_on())                      # found in Device
print(lap.specs())                         # found in Laptop
print(lap.category)                        # class attribute of Device
print(vars(lap))                           # both set on the object
print("power_on" in vars(Laptop), "power_on" in vars(Device))
