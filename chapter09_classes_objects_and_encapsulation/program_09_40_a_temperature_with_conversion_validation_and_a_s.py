class Temperature:
    ABSOLUTE_ZERO = -273.15

    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        value = float(value)                    # conversion
        if value < Temperature.ABSOLUTE_ZERO:   # validation
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):                       # derived view
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (float(value) - 32) * 5 / 9

t = Temperature("36.6")                         # text is converted
print(t.celsius, round(t.fahrenheit, 2))
t.fahrenheit = 212
print(t.celsius, t.fahrenheit)
try:
    t.celsius = -300
except ValueError as e:
    print("ValueError:", e)
