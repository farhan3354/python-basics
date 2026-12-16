class Component:
    def startup(self):
        print("Component is start")

class PowerDevice(Component):
    def startup(self):
        print("PowerDevice is start")
        super().startup()

class NetwordDevice(Component):
    def startup(self):
        print("NetwordDevice is start")
        super().startup()

class SmartLift(PowerDevice, NetwordDevice):
    def startup(self):
        print("SmartLift is start")
        super().startup()

lift = SmartLift()
lift.startup()
print("MRO Order:", [c.__name__ for c in SmartLift.mro()])
