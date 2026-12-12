class Device:
    def __init__(self):
        self.__id = "D-1"           # becomes _Device__id

    def device_id(self):
        return self.__id

class Phone(Device):
    def __init__(self):
        super().__init__()
        self.__id = "P-9"           # becomes _Phone__id: no clash

    def phone_id(self):
        return self.__id

p = Phone()
print(p.device_id(), p.phone_id())
print(sorted(vars(p)))
