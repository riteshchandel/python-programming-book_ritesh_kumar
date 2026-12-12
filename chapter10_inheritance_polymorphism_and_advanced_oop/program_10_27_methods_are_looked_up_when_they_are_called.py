class Sensor:
    def read(self):
        return "raw value"

class CalibratedSensor(Sensor):
    def read(self):
        return "calibrated value"

def poll(sensors):
    return [s.read() for s in sensors]   # which read()? decided now

devices = [Sensor(), CalibratedSensor()]
print(poll(devices))

def read_in_celsius(self):                   # replace a method later
    return "value in °C"

Sensor.read = read_in_celsius                # affects existing objects
print(poll(devices))

devices[0].read = lambda: "one-off value"    # on one instance only
print(poll(devices), type(devices[0].read).__name__)
