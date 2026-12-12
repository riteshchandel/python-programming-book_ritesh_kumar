class Person:
    def __init__(self, age):
        self.age = age

    @property
    def age(self):
        return self.age                   # calls this getter again!

    @age.setter
    def age(self, value):
        self.age = value                  # calls this setter again!

try:
    Person(20)
except RecursionError as e:
    print("RecursionError:", e)
