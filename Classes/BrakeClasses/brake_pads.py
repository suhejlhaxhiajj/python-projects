from VehicleFactory.Classes.BrakeClasses.brakes import Brakes
from VehicleFactory.Classes.WheelClasses.wheel import Wheel

class BrakePads(Brakes):
    wheel: Wheel
    name: str

    def __init__(self, name, wheel: Wheel):
        print('Called "BrakePads.__init__" Method')
        self.name = name
        self.wheel = wheel
        super().__init__()
        print(f'Just created new "Wheel-Brakes" with the default data and the input characteristics')
        print(self)

    def activate(self, level): #@TODO kjo metode duhet te perdoret vetem brenda transmitorit/differencialeit ne menyre qe ndalimi i rrotave te jete ne menyre paralele
        print('Called "BrakePads.activate" Method')
        self.press_level = level
        self.wheel.speed_down(level)
        print(self)

    def deactivate(self, level):
        print('Called "BrakePads.deactivate" Method')
        self.press_level = level
        self.wheel.speed_up(level)
        print(self)

    def __str__(self):
        print('Called "BrakePads.__str__" Method')
        return f"BrakePads: name: {self.name} | Status: {self.press_level}/{self.PRESS_LEVEL_MAX} | wheel:[ {self.wheel}]"
