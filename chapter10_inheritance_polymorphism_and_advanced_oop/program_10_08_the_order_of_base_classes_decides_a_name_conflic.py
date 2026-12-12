class Camera:
    def describe(self):
        return "camera"

class Phone:
    def describe(self):
        return "phone"

class SmartphoneA(Phone, Camera):
    pass

class SmartphoneB(Camera, Phone):
    pass

print(SmartphoneA().describe())        # the first base wins
print(SmartphoneB().describe())
print([c.__name__ for c in SmartphoneA.__mro__])
