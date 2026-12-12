class Person:
    def __init__(self, name, weight_kg, height_m):
        self.name = name
        self.weight_kg = weight_kg
        self.height_m = height_m

    @property
    def bmi(self):                        # computed on every read
        return round(self.weight_kg / self.height_m ** 2, 1)

    @property
    def category(self):
        b = self.bmi
        if b < 18.5:
            return "underweight"
        if b < 25:
            return "normal"
        return "overweight" if b < 30 else "obese"

p = Person("Kabir", 68, 1.75)
print(p.bmi, p.category)
p.weight_kg = 80                          # bmi follows automatically
print(p.bmi, p.category)
