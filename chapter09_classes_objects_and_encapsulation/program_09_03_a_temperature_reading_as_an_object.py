class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return (9 / 5) * self.celsius + 32

    def describe(self):
        return (f"{self.celsius:.1f} °C = "
                f"{self.to_fahrenheit():.1f} °F")

morning = Temperature(22.5)        # Delhi, a winter morning
afternoon = Temperature(31.0)

print(morning.describe())
print(afternoon.describe())
